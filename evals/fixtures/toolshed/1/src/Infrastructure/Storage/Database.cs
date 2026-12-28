using Microsoft.Data.Sqlite;

namespace Toolshed.Infrastructure.Storage;

public class Database(string connection)
{
    public SqliteConnection Open()
    {
        var c = new SqliteConnection(connection);
        c.Open();
        return c;
    }

    public void Create()
    {
        using var c = Open();
        var cmd = c.CreateCommand();
        cmd.CommandText = """
            create table if not exists tools (id integer primary key, name text not null, fee_per_day text not null);
            create table if not exists loans (id integer primary key, tool_id integer not null, member text not null,
                due_at text not null, returned_at text, fee text not null default '0');
            """;
        cmd.ExecuteNonQuery();
    }
}
