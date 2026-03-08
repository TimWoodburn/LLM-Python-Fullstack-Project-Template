const LOG_FORMAT = import.meta.env.VITE_LOG_FORMAT || "pretty";
const SERVICE_NAME = "frontend";

type LogLevel = "debug" | "info" | "warn" | "error";

interface LogEvent {
    timestamp: string;
    level: LogLevel;
    service: string;
    message: string;
    [key: string]: any;
}

const emitLog = (level: LogLevel, message: string, context?: Record<string, any>) => {
    if (LOG_FORMAT === "json") {
        const entry: LogEvent = {
            timestamp: new Date().toISOString(),
            level,
            service: SERVICE_NAME,
            message,
            ...context,
        };
        console.log(JSON.stringify(entry));
    } else {
        const consoleMethod = level === "debug" ? console.debug : level === "info" ? console.info : level === "warn" ? console.warn : console.error;
        consoleMethod(`[${level.toUpperCase()}] ${message}`, context || "");
    }
};

export const logger = {
    debug: (msg: string, ctx?: Record<string, any>) => emitLog("debug", msg, ctx),
    info: (msg: string, ctx?: Record<string, any>) => emitLog("info", msg, ctx),
    warn: (msg: string, ctx?: Record<string, any>) => emitLog("warn", msg, ctx),
    error: (msg: string, ctx?: Record<string, any>) => emitLog("error", msg, ctx),
};
