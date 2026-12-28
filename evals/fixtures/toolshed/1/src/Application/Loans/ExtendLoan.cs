using Toolshed.Domain;
using Toolshed.Shared;

namespace Toolshed.Application.Loans;

public class ExtendLoan(ILoanStore loans, IAuditLog audit)
{
    public async Task<Outcome<DateTime>> Handle(int id, CancellationToken ct)
    {
        var loan = await loans.Find(id, ct) ?? throw new InvalidOperationException($"There is no loan {id}.");
        loan.DueAt = loan.DueAt.AddDays(Loan.Days);
        await loans.Update(loan, ct);
        audit.Write(loan.Member, $"extended {id}");
        return Outcome<DateTime>.Good(loan.DueAt);
    }
}
