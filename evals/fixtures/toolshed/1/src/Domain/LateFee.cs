namespace Toolshed.Domain;

public static class LateFee
{
    /// <summary>A started day counts as a whole day.</summary>
    public static decimal For(Tool tool, Loan loan)
    {
        double days = Math.Ceiling((loan.ReturnedAt!.Value - loan.DueAt).TotalDays);
        double fee = days * (double)tool.FeePerDay;
        return (decimal)fee;
    }
}
