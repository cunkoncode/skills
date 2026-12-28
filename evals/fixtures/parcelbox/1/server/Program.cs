var app = WebApplication.CreateBuilder(args).Build();
var db = Environment.GetEnvironmentVariable("DB") ?? "Host=localhost;Database=parcelbox";
var parcels = new Parcels(db);

app.MapGet("/parcels", (string resident) => parcels.For(resident));
app.MapPost("/parcels/{id}/open", async (int id, HttpRequest r) =>
{
    await parcels.Open(id, r.Headers["X-Resident"]!);
    return Results.Ok();
});
app.Run();
