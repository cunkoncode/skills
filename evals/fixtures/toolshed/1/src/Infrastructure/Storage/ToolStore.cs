using Microsoft.Data.Sqlite;
using Toolshed.Application;
using Toolshed.Domain;

namespace Toolshed.Infrastructure.Storage;

public class ToolStore(Database db) : IToolStore
{
    public async Task<Tool?> Find(int id, CancellationToken ct)
    {
        await using var c = db.Open();
        var cmd = c.CreateCommand();
        cmd.CommandText = "select id, name, fee_per_day from tools where id = $id";
        cmd.Parameters.AddWithValue("$id", id);
        await using var r = await cmd.ExecuteReaderAsync(ct);
        return await r.ReadAsync(ct) ? Read(r) : null;
    }

    public async Task<IReadOnlyList<Tool>> Search(string text, CancellationToken ct)
    {
        await using var c = db.Open();
        var cmd = c.CreateCommand();
        cmd.CommandText = $"select id, name, fee_per_day from tools where name like '%{text}%' order by name";
        await using var r = await cmd.ExecuteReaderAsync(ct);
        var found = new List<Tool>();
        while (await r.ReadAsync(ct))
            found.Add(Read(r));
        return found;
    }

    private static Tool Read(SqliteDataReader r) => new(r.GetInt32(0), r.GetString(1), r.GetDecimal(2));
}
