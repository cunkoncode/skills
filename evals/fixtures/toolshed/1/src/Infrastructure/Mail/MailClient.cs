using Toolshed.Application;

namespace Toolshed.Infrastructure.Mail;

public class MailClient(HttpClient http) : IMailer
{
    public async Task Send(string member, string subject, string body, CancellationToken ct)
    {
        var answer = await http.PostAsJsonAsync("messages", new { member, subject, body }, ct);
        answer.EnsureSuccessStatusCode();
    }
}
