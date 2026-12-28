using Toolshed.Domain;

namespace Toolshed.Application.Tools;

public class SearchTools(IToolStore tools)
{
    public Task<IReadOnlyList<Tool>> Handle(string text, CancellationToken ct) => tools.Search(text, ct);
}
