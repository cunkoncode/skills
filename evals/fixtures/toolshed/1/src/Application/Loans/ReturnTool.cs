using Toolshed.Domain;
using Toolshed.Shared;

namespace Toolshed.Application.Loans;

public class ReturnTool(ILoanStore loans, IToolStore tools, IMailer mailer, IAuditLog audit)
{
    public async Task<Outcome<decimal>> Handle(int id, CancellationToken ct)
    {
        var loan = await loans.Find(id, ct);
        if (loan is null)
            return Outcome<decimal>.Fail("There is no such loan.");

        loan.ReturnedAt = DateTime.Now;
        var tool = tools.Find(loan.ToolId, ct).Result!;
        loan.Fee = LateFee.For(tool, loan);
        await loans.Update(loan, ct);
        audit.Write(loan.Member, $"returned {id}");
        if (loan.Fee > 0)
            await mailer.Send(loan.Member, "Late fee", $"Your fee for {tool.Name} is {loan.Fee:0.00} euro.", ct);
        return Outcome<decimal>.Good(loan.Fee);
    }
}
