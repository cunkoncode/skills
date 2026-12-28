using Microsoft.Data.Sqlite;
using Toolshed.Application;
using Toolshed.Domain;

namespace Toolshed.Infrastructure.Storage;

public class LoanStore(Database db) : ILoanStore
{
    private const string Columns = "select id, tool_id, member, due_at, returned_at, fee from loans ";

    public async Task<Loan?> Find(int id, CancellationToken ct) =>
        (await Query("where id = $a", ct, id)).FirstOrDefault();

    public async Task<Loan?> OpenLoanOf(int toolId, CancellationToken ct) =>
        (await Query("where tool_id = $a and returned_at is null", ct, toolId)).FirstOrDefault();

    public Task<IReadOnlyList<Loan>> OfMember(string member, CancellationToken ct) =>
        Query("where member = $a order by id", ct, member);

    public Task<IReadOnlyList<Loan>> Open(CancellationToken ct) => Query("where returned_at is null", ct);

    public Task<IReadOnlyList<Loan>> Returned(DateTime from, DateTime to, CancellationToken ct) =>
        Query("where returned_at >= $a and returned_at < $b", ct, from, to);

    public async Task<int> Add(Loan loan, CancellationToken ct)
    {
        await using var c = db.Open();
        var cmd = c.CreateCommand();
        cmd.CommandText = "insert into loans (tool_id, member, due_at) values ($tool, $member, $due); select last_insert_rowid()";
        cmd.Parameters.AddWithValue("$tool", loan.ToolId);
        cmd.Parameters.AddWithValue("$member", loan.Member);
        cmd.Parameters.AddWithValue("$due", loan.DueAt);
        return Convert.ToInt32(await cmd.ExecuteScalarAsync(ct));
    }

    public async Task Update(Loan loan, CancellationToken ct)
    {
        await using var c = db.Open();
        var cmd = c.CreateCommand();
        cmd.CommandText = "update loans set due_at = $due, returned_at = $back, fee = $fee where id = $id";
        cmd.Parameters.AddWithValue("$due", loan.DueAt);
        cmd.Parameters.AddWithValue("$back", (object?)loan.ReturnedAt ?? DBNull.Value);
        cmd.Parameters.AddWithValue("$fee", loan.Fee);
        cmd.Parameters.AddWithValue("$id", loan.Id);
        await cmd.ExecuteNonQueryAsync(ct);
    }

    private async Task<IReadOnlyList<Loan>> Query(string where, CancellationToken ct, object? a = null, object? b = null)
    {
        await using var c = db.Open();
        var cmd = c.CreateCommand();
        cmd.CommandText = Columns + where;
        if (a is not null) cmd.Parameters.AddWithValue("$a", a);
        if (b is not null) cmd.Parameters.AddWithValue("$b", b);
        await using var r = await cmd.ExecuteReaderAsync(ct);
        var found = new List<Loan>();
        while (await r.ReadAsync(ct))
            found.Add(new Loan
            {
                Id = r.GetInt32(0), ToolId = r.GetInt32(1), Member = r.GetString(2), DueAt = r.GetDateTime(3),
                ReturnedAt = r.IsDBNull(4) ? null : r.GetDateTime(4), Fee = r.GetDecimal(5)
            });
        return found;
    }
}
