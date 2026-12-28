using Toolshed.Application;

namespace Toolshed.Infrastructure.Storage;

public class SystemClock : IClock
{
    public DateTime UtcNow => DateTime.UtcNow;
}
