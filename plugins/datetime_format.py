import datetime


default_format = "%Y-%m-%dT%H:%M:%S"
default_format_utc = "%Y-%m-%dT%H:%M:%SZ"
default_format_with_offset = "%Y-%m-%dT%H:%M:%S%z"
default_format_with_factional_seconds = "%Y-%m-%dT%H:%M:%S.%f"
default_format_with_factional_seconds_utc = "%Y-%m-%dT%H:%M:%S.%fZ"
default_format_with_factional_seconds_with_offset = "%Y-%m-%dT%H:%M:%S.%f%z"

formats = [
    default_format,
    default_format_utc,
    default_format_with_offset,
    default_format_with_factional_seconds,
    default_format_with_factional_seconds_utc,
    default_format_with_factional_seconds_with_offset,
]


def on_env(env, config, files, **kwargs):
    def datetime_parse(value, format=None):
        if format is None:
            for format_string in formats:
                try:
                    return datetime.datetime.strptime(
                        str(value), format_string
                    ).astimezone(datetime.UTC)
                except ValueError:
                    pass
            raise Exception(
                "The input date does not match the ISO 8601 format with or without offset."
            )

        return datetime.datetime.strptime(str(value), format).astimezone(datetime.UTC)

    def datetime_format(value, format=None):
        if format is None:
            format = default_format_with_offset
        return value.strftime(format)

    env.filters["datetime_format"] = datetime_format
    env.filters["datetime_parse"] = datetime_parse
