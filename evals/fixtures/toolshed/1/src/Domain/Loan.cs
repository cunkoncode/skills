namespace Toolshed.Domain;

public class Loan
{
    public const int Days = 14;

    public int Id { get; set; }
    public int ToolId { get; set; }
    public string Member { get; set; } = "";
    public DateTime DueAt { get; set; }
    public DateTime? ReturnedAt { get; set; }
    public decimal Fee { get; set; }

    public static Loan Start(int toolId, string member, DateTime now) =>
        new() { ToolId = toolId, Member = member, DueAt = now.AddDays(Days) };
}
