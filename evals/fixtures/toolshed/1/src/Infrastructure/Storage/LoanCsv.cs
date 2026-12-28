using System.Text;

namespace Toolshed.Infrastructure.Storage;

public class LoanCsv(Database db)
{
    public async Task<string> Fees(DateTime from, DateTime to)
    {
        await using var c = db.Open();
        var cmd = c.CreateCommand();
        cmd.CommandText = "select member, fee from loans where returned_at >= $from and returned_at < $to and fee > 0";
        cmd.Parameters.AddWithValue("$from", from);
        cmd.Parameters.AddWithValue("$to", to);
        await using var r = await cmd.ExecuteReaderAsync();
        var csv = new StringBuilder("member,fee\n");
        while (await r.ReadAsync())
            csv.Append(r.GetString(0)).Append(',').Append(r.GetDecimal(1)).Append('\n');
        return csv.ToString();
    }
}
