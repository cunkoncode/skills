using Toolshed.Application;
using Toolshed.Application.Loans;

namespace Toolshed.Api;

public record BorrowRequest(int ToolId);

public static class LoanEndpoints
{
    public static void MapLoans(this WebApplication app)
    {
        app.MapPost("/loans", async (BorrowRequest body, HttpContext http, BorrowTool handler, CancellationToken ct) =>
            Http.From(await handler.Handle(body.ToolId, http.Member(), ct))).RequireMember();

        app.MapPost("/loans/{id:int}/extend", async (int id, ExtendLoan handler, CancellationToken ct) =>
            Http.From(await handler.Handle(id, ct))).RequireMember();

        app.MapPost("/loans/{id:int}/return", async (int id, ReturnTool handler, CancellationToken ct) =>
            Http.From(await handler.Handle(id, ct))).RequireDesk();

        app.MapGet("/loans", async (HttpContext http, ILoanStore loans, CancellationToken ct) =>
            await loans.OfMember(http.Member(), ct)).RequireMember();
    }
}
