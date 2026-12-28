package example;

import java.io.FileWriter;
import java.sql.DriverManager;

public class Export {
    public static void main(String[] args) throws Exception {
        var db = DriverManager.getConnection(System.getenv("DB"));
        var rows = db.createStatement().executeQuery(
            "select count(*), sum(price) from parcels where company = " + args[0] + " and month = '" + args[1] + "'");
        rows.next();
        var out = new FileWriter("invoice-" + args[0] + ".csv");
        out.write(args[0] + ";" + rows.getInt(1) + ";" + rows.getDouble(2) + "\n");
        out.close();
    }
}
