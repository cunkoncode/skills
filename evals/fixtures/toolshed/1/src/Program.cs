using Toolshed.Api;
using Toolshed.Application;
using Toolshed.Application.Loans;
using Toolshed.Application.Reports;
using Toolshed.Application.Tools;
using Toolshed.Infrastructure.Mail;
using Toolshed.Infrastructure.Storage;
using Toolshed.Shared;

var builder = WebApplication.CreateBuilder(args);
var db = builder.Configuration["Database"] ?? "Data Source=toolshed.db";

builder.Services.AddSingleton<IClock, SystemClock>();
builder.Services.AddSingleton<IAuditLog, AuditLog>();
builder.Services.AddSingleton(new Database(db));
builder.Services.AddScoped<ILoanStore, LoanStore>();
builder.Services.AddScoped<IToolStore, ToolStore>();
builder.Services.AddScoped<BorrowTool>();
builder.Services.AddScoped<ReturnTool>();
builder.Services.AddScoped<ExtendLoan>();
builder.Services.AddScoped<SearchTools>();
builder.Services.AddScoped<LoanCsv>();
builder.Services.AddHttpClient<IMailer, MailClient>(c => c.BaseAddress = new Uri(builder.Configuration["Mail"] ?? "http://mail.example/"));
builder.Services.AddHostedService<LateReminder>();

var app = builder.Build();
app.Services.GetRequiredService<Database>().Create();
app.MapGet("/health", () => "ok");
app.MapLoans();
app.MapTools();
app.MapReports();
app.Run();
