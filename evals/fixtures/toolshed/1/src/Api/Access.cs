namespace Toolshed.Api;

public static class Access
{
    public static string Member(this HttpContext http) => http.Request.Headers["X-Member"].ToString();

    public static RouteHandlerBuilder RequireMember(this RouteHandlerBuilder route) =>
        route.AddEndpointFilter(async (c, next) =>
            c.HttpContext.Member() == "" ? Results.Unauthorized() : await next(c));

    public static RouteHandlerBuilder RequireDesk(this RouteHandlerBuilder route) =>
        route.AddEndpointFilter(async (c, next) =>
            c.HttpContext.Request.Headers["X-Role"] != "desk" ? Results.StatusCode(403) : await next(c));
}
