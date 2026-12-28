using Toolshed.Shared;

namespace Toolshed.Api;

public static class Http
{
    public static IResult From<T>(Outcome<T> outcome) =>
        outcome.Ok ? Results.Ok(outcome.Value) : Results.Problem(outcome.Error, statusCode: 409);
}
