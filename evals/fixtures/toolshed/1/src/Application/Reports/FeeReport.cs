using System.Text;
using Toolshed.Infrastructure.Storage;

namespace Toolshed.Application.Reports;

public static class FeeReport
{
    public static void MapReports(this WebApplication app)
    {
        app.MapGet("/reports/fees", async (int year, int month, LoanCsv csv) =>
        {
            var from = new DateTime(year, month, 1);
            return Results.Text(await csv.Fees(from, from.AddMonths(1)), "text/csv", Encoding.UTF8);
        });
    }
}
