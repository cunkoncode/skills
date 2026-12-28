using Toolshed.Domain;
using Toolshed.Shared;

namespace Toolshed.Application.Loans;

public class BorrowTool(IToolStore tools, ILoanStore loans, IClock clock, IAuditLog audit)
{
    public async Task<Outcome<int>> Handle(int toolId, string member, CancellationToken ct)
    {
        var tool = await tools.Find(toolId, ct);
        if (tool is null)
            return Outcome<int>.Fail("This tool does not exist.");
        if (await loans.OpenLoanOf(toolId, ct) is not null)
            return Outcome<int>.Fail("Somebody else has this tool.");

        var id = await loans.Add(Loan.Start(toolId, member, clock.UtcNow), ct);
        audit.Write(member, $"borrowed {toolId}");
        return Outcome<int>.Good(id);
    }
}
