def register(ctx):
    # The validation subprocess must have the plugin's declared dependency.
    import humanize

    assert humanize.intcomma(1000) == "1,000"
