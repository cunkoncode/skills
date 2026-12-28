using Microsoft.Extensions.Hosting;

namespace Toolshed.Application.Loans;

public class LateReminder(IServiceScopeFactory scopes, IClock clock) : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken stop)
    {
        while (!stop.IsCancellationRequested)
        {
            using var scope = scopes.CreateScope();
            var loans = scope.ServiceProvider.GetRequiredService<ILoanStore>();
            var mailer = scope.ServiceProvider.GetRequiredService<IMailer>();
            foreach (var loan in await loans.Open(stop))
                if (loan.DueAt < clock.UtcNow)
                    await mailer.Send(loan.Member, "Please bring the tool back", $"Loan {loan.Id} is late.", stop);
            await Task.Delay(TimeSpan.FromHours(24), stop);
        }
    }
}
