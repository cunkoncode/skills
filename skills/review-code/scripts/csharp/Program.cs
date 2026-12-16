// Facts about C# source, from Roslyn. Reads files only: the reviewed repo is never built or run.
using System.Text.Json;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;
using Microsoft.CodeAnalysis.CSharp.Syntax;

var root = Path.GetFullPath(args[0]);
var outFile = args[1];
var skip = new[] { "bin", "obj", "Migrations", "node_modules", ".git" };
var files = Directory.EnumerateFiles(root, "*.cs", SearchOption.AllDirectories)
    .Where(f => !Path.GetRelativePath(root, f).Split(Path.DirectorySeparatorChar).Any(skip.Contains))
    .Where(f => !f.EndsWith(".g.cs") && !f.EndsWith(".Designer.cs")).OrderBy(f => f).ToList();
var trees = files.Select(f => CSharpSyntaxTree.ParseText(File.ReadAllText(f), path: Path.GetRelativePath(root, f))).ToList();

// Implicit usings and reference assemblies: framework from the SDK, packages from the local NuGet cache if present.
var implicitUsings = "System,System.Collections.Generic,System.IO,System.Linq,System.Net.Http,System.Net.Http.Json,System.Threading,System.Threading.Tasks,Microsoft.AspNetCore.Builder,Microsoft.AspNetCore.Hosting,Microsoft.AspNetCore.Http,Microsoft.AspNetCore.Routing,Microsoft.Extensions.Configuration,Microsoft.Extensions.DependencyInjection,Microsoft.Extensions.Hosting,Microsoft.Extensions.Logging";
var global = CSharpSyntaxTree.ParseText(string.Concat(implicitUsings.Split(',').Select(u => $"global using {u};\n")), path: "<global>");
var have = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
var refs = new List<MetadataReference>();
void AddDir(string dir)
{
    foreach (var dll in Directory.EnumerateFiles(dir, "*.dll"))
    {
        try { System.Reflection.AssemblyName.GetAssemblyName(dll); } catch { continue; }
        if (have.Add(Path.GetFileName(dll))) refs.Add(MetadataReference.CreateFromFile(dll));
    }
}
var runtime = Path.GetDirectoryName(typeof(object).Assembly.Location);
var shared = Path.GetFullPath(Path.Combine(runtime, "..", ".."));
foreach (var fw in Directory.EnumerateDirectories(shared))
    AddDir(Directory.EnumerateDirectories(fw).OrderBy(d => d).Last());
var cache = Environment.GetEnvironmentVariable("NUGET_PACKAGES") ?? Path.Combine(Environment.GetEnvironmentVariable("HOME") ?? "", ".nuget/packages");
if (Directory.Exists(cache))
    foreach (var pkg in Directory.EnumerateDirectories(cache))
    {
        var ver = Directory.EnumerateDirectories(pkg).OrderByDescending(v => Version.TryParse(Path.GetFileName(v).Split('-')[0], out var x) ? x : new Version()).FirstOrDefault();
        if (ver == null) continue;
        var tfm = new[] { "net10.0", "net9.0", "net8.0", "net7.0", "net6.0", "netstandard2.1", "netstandard2.0" }
            .Select(t => Path.Combine(ver, "lib", t)).FirstOrDefault(Directory.Exists);
        if (tfm != null) AddDir(tfm);
    }
var comp = CSharpCompilation.Create("facts", trees.Append(global), refs, new CSharpCompilationOptions(OutputKind.ConsoleApplication));

int Line(SyntaxNode n) => n.GetLocation().GetLineSpan().StartLinePosition.Line + 1;
string Area(string path) => path.Contains('/') ? path[..path.IndexOf('/')] : "(root)";
bool IsBlockOwner(SyntaxNode n) => n is IfStatementSyntax or ForStatementSyntax or ForEachStatementSyntax or WhileStatementSyntax or DoStatementSyntax
    or SwitchStatementSyntax or TryStatementSyntax or LockStatementSyntax or UsingStatementSyntax;

var methods = new List<object>();
var undocumented = new List<object>();
var asyncNames = new List<object>();
var fieldNames = new List<object>();
var multiType = new List<object>();
var declared = new List<(IMethodSymbol sym, SyntaxNode node, string path)>();
var used = new HashSet<ISymbol>(SymbolEqualityComparer.Default);
var deps = new Dictionary<(string from, string to), Dictionary<string, int>>();

foreach (var tree in trees)
{
    var model = comp.GetSemanticModel(tree);
    var path = tree.FilePath;
    var top = tree.GetRoot();
    var typeNames = top.DescendantNodes().Where(n => n is BaseTypeDeclarationSyntax && n.Parent is not TypeDeclarationSyntax)
        .Select(n => ((BaseTypeDeclarationSyntax)n).Identifier.Text).Distinct().ToList();
    if (typeNames.Count > 1) multiType.Add(new { file = path, types = typeNames });

    foreach (var node in top.DescendantNodes())
    {
        if (node is BaseMethodDeclarationSyntax or LocalFunctionStatementSyntax)
        {
            SyntaxNode body = node is BaseMethodDeclarationSyntax b ? (SyntaxNode)b.Body ?? b.ExpressionBody : (SyntaxNode)((LocalFunctionStatementSyntax)node).Body;
            if (body != null)
            {
                // Lines of code as analyzer S138 counts them: lines holding code, without blank, comment and brace-only lines.
                var lines = body.DescendantTokens().Where(t => !t.IsKind(SyntaxKind.OpenBraceToken) && !t.IsKind(SyntaxKind.CloseBraceToken))
                    .Select(t => t.GetLocation().GetLineSpan())
                    .SelectMany(p => Enumerable.Range(p.StartLinePosition.Line, p.EndLinePosition.Line - p.StartLinePosition.Line + 1))
                    .Distinct().Count();
                var depth = body.DescendantNodes().Where(IsBlockOwner)
                    .Select(n => n.AncestorsAndSelf().TakeWhile(a => a != node).Count(a => IsBlockOwner(a) && !(a is IfStatementSyntax && a.Parent is ElseClauseSyntax))).DefaultIfEmpty(0).Max();
                var name = node switch { MethodDeclarationSyntax m => m.Identifier.Text, ConstructorDeclarationSyntax c => c.Identifier.Text, LocalFunctionStatementSyntax l => l.Identifier.Text, _ => node.Kind().ToString() };
                methods.Add(new { file = path, line = Line(node), name, lines, nesting = depth });
            }
        }
        if (node is MemberDeclarationSyntax md && node is not BaseNamespaceDeclarationSyntax && node is not GlobalStatementSyntax)
        {
            var sym = node is BaseFieldDeclarationSyntax f ? model.GetDeclaredSymbol(f.Declaration.Variables[0]) : model.GetDeclaredSymbol(node);
            var visible = sym != null;
            for (var s = sym; s != null && s.Kind != SymbolKind.Namespace; s = s.ContainingSymbol)
                visible &= s.DeclaredAccessibility is Accessibility.Public or Accessibility.Protected or Accessibility.ProtectedOrInternal;
            if (visible && sym is not IMethodSymbol { IsOverride: true } && !md.GetLeadingTrivia().ToFullString().Contains("///"))
                undocumented.Add(new { file = path, line = Line(node), name = sym.Name });
        }
        if (node is MethodDeclarationSyntax mds && model.GetDeclaredSymbol(mds) is IMethodSymbol ms)
        {
            declared.Add((ms, mds, path));
            if (ms.ReturnType.Name is "Task" or "ValueTask" or "IAsyncEnumerable" && !ms.Name.EndsWith("Async") && !ms.IsOverride && ms.Name != "Main")
                asyncNames.Add(new { file = path, line = Line(mds), name = ms.Name });
        }
        if (node is FieldDeclarationSyntax fd && !fd.Modifiers.Any(m => m.IsKind(SyntaxKind.ConstKeyword) || m.IsKind(SyntaxKind.StaticKeyword) || m.IsKind(SyntaxKind.PublicKeyword) || m.IsKind(SyntaxKind.InternalKeyword) || m.IsKind(SyntaxKind.ProtectedKeyword)))
            foreach (var v in fd.Declaration.Variables.Where(v => !v.Identifier.Text.StartsWith('_')))
                fieldNames.Add(new { file = path, line = Line(v), name = v.Identifier.Text });

        if (node is SimpleNameSyntax name2)
        {
            var info = model.GetSymbolInfo(name2);
            foreach (var s in info.Symbol != null ? new[] { info.Symbol } : info.CandidateSymbols.ToArray())
            {
                if (s is IMethodSymbol m) used.Add((m.ReducedFrom ?? m).OriginalDefinition);
                var type = s as INamedTypeSymbol ?? s.ContainingType;
                var decl = type?.OriginalDefinition.DeclaringSyntaxReferences.FirstOrDefault();
                if (decl == null) continue;
                var key = (Area(path), Area(decl.SyntaxTree.FilePath));
                if (key.Item1 == key.Item2) continue;
                if (!deps.TryGetValue(key, out var map)) deps[key] = map = new();
                map.TryAdd(path, Line(name2));
            }
        }
    }
}

// A method counts as used when it, or an interface member it implements, is named somewhere in source.
bool Used(IMethodSymbol m)
{
    if (used.Contains(m.OriginalDefinition) || (m.PartialDefinitionPart != null && used.Contains(m.PartialDefinitionPart))) return true;
    foreach (var i in m.ContainingType.AllInterfaces)
        foreach (var member in i.GetMembers().OfType<IMethodSymbol>())
            if (SymbolEqualityComparer.Default.Equals(m.ContainingType.FindImplementationForInterfaceMember(member), m))
                if (used.Contains(member.OriginalDefinition) || member.DeclaringSyntaxReferences.Length == 0) return true;
    return false;
}
var unused = declared.Where(d => !d.sym.IsOverride && d.sym.Name != "Main" && d.sym.MethodKind == MethodKind.Ordinary
        && d.sym.ContainingType.TypeKind != TypeKind.Interface && ((MethodDeclarationSyntax)d.node).AttributeLists.Count == 0 && !Used(d.sym))
    .Select(d => new { file = d.path, line = Line(d.node), name = d.sym.ContainingType.Name + "." + d.sym.Name }).ToList();

var facts = new
{
    tool = "roslyn",
    files = files.Count,
    methods,
    undocumented,
    asyncWithoutSuffix = asyncNames,
    privateFieldsWithoutUnderscore = fieldNames,
    filesWithSeveralTypes = multiType,
    noReferenceInSource = unused,
    areaDependencies = deps.OrderBy(d => d.Key.from).ThenBy(d => d.Key.to)
        .Select(d => new { from = d.Key.from, to = d.Key.to, files = d.Value.Select(f => new { file = f.Key, line = f.Value }).ToList() }).ToList(),
};
File.WriteAllText(outFile, JsonSerializer.Serialize(facts));
