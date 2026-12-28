using Toolshed.Domain;

namespace Toolshed.Application;

public interface IClock
{
    DateTime UtcNow { get; }
}

public interface ILoanStore
{
    Task<Loan?> Find(int id, CancellationToken ct);
    Task<Loan?> OpenLoanOf(int toolId, CancellationToken ct);
    Task<IReadOnlyList<Loan>> OfMember(string member, CancellationToken ct);
    Task<IReadOnlyList<Loan>> Open(CancellationToken ct);
    Task<IReadOnlyList<Loan>> Returned(DateTime from, DateTime to, CancellationToken ct);
    Task<int> Add(Loan loan, CancellationToken ct);
    Task Update(Loan loan, CancellationToken ct);
}

public interface IToolStore
{
    Task<Tool?> Find(int id, CancellationToken ct);
    Task<IReadOnlyList<Tool>> Search(string text, CancellationToken ct);
}

public interface IMailer
{
    Task Send(string member, string subject, string body, CancellationToken ct);
}
