from datetime import datetime

def on_env(env, config, files, **kwargs):
    def datetime_parse(value, format="%y-%m-%d %H:%M"):
        return datetime.strptime(str(value), format)

    def datetime_format(value, format="%y-%m-%d %H:%M"):
        return value.strftime(format)

    env.filters["datetime_format"] = datetime_format
    env.filters["datetime_parse"] = datetime_parse
