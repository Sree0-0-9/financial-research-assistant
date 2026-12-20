# Financial research assistant | Did growth improve gross profit?

**Sreenath Suman | Independent prototype.** Koru Parcel and Tide Timber are fictitious companies. All financial information was invented for this exercise. This is a two period evidence lookup, not an investment recommendation or an autonomous agent.

## Start here

Read [the sample comparison](Example.md) and check its numbers against [the source data](facts.csv). The local Python demonstration works without credentials. The optional cloud integrations have not been run.

[Download the complete project (ZIP)](https://github.com/Sree0-0-9/financial-research-assistant/archive/refs/heads/main.zip)

## Run in Python 3.10 or later

```
python research.py
python research.py "Koru revenue and gross profit"
python research.py "Compare gross margins"
python verify.py
```

Default mode needs no key or network. A fixed SQL query reads the [eight financial facts](facts.csv) in NZD thousands from SQLite. The local selector recognises the two issuer names and a small vocabulary. Python computes the amounts and margin changes. Every result includes source IDs.

Koru revenue increased NZ$1.8m, but direct costs increased NZ$1.95m. Gross profit fell NZ$150k and margin declined 5 percentage points. Tide increased gross margin by 3 points. The data does not explain why. Look for product mix and carrier cost evidence before assigning a cause.

## Optional integrations, not used in the sample

* **Snowflake:** run [snowflake.sql](snowflake.sql) in an empty demo schema. Configure a named, read only connection to that schema with the Snowflake Python connector. Set SNOWFLAKE_CONNECTION_NAME, then add `--snowflake`. Do not use a production schema.
* **Claude:** set ANTHROPIC_API_KEY and CLAUDE_MODEL outside the repository. Add `--claude` only when authorised to send the synthetic question and eight candidate labels to Anthropic. This can incur usage charges. No query access or arbitrary text generation is delegated to the model.
* A model may select irrelevant but valid labels. Check relevance manually. An unknown label fails validation. Missing periods, undefined margins and unsupported comparisons do not become zero. No credentials are supplied. Offline tests are not evidence of a successful cloud call.

[Claude Messages API](https://platform.claude.com/docs/en/api/messages/create) | [Snowflake connector](https://docs.snowflake.com/en/developer-guide/python-connector/python-connector-connect)
