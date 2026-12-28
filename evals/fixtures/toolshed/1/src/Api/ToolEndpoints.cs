using Toolshed.Application.Tools;

namespace Toolshed.Api;

public static class ToolEndpoints
{
    public static void MapTools(this WebApplication app)
    {
        app.MapGet("/tools", async (string? q, SearchTools handler, CancellationToken ct) =>
            await handler.Handle(q ?? "", ct)).RequireMember();
    }
}
