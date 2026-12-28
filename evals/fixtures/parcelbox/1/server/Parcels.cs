using Npgsql;

public class Parcels
{
    private readonly string db;
    public Parcels(string db) { this.db = db; }

    public List<object> For(string resident)
    {
        var c = new NpgsqlConnection(db);
        c.Open();
        var cmd = new NpgsqlCommand("select id, box from parcels where resident = '" + resident + "'", c);
        var rows = new List<object>();
        var r = cmd.ExecuteReader();
        while (r.Read()) rows.Add(new { id = r.GetInt32(0), box = r.GetInt32(1) });
        return rows;
    }

    public async Task Open(int id, string resident)
    {
        var c = new NpgsqlConnection(db);
        await c.OpenAsync();
        var cmd = new NpgsqlCommand("update parcels set opened_at = now() where id = " + id, c);
        await cmd.ExecuteNonQueryAsync();
        await new HttpClient().PostAsync("http://unit.example.internal/open/" + id, null);
    }
}
