# Agentic AI Practice

Small Python experiments with the OpenAI API and tokenization.

## Scripts

- `agents.py` sends a question to the OpenAI Responses API using the `gpt-4o` model.
- `tokenizer.py` encodes a sample string with the `tiktoken` encoding for `gpt-4o` and prints its token IDs and count.

## Setup

Use Python 3.10 or later. From the project directory, install the packages used by the scripts:

```powershell
python -m pip install openai python-dotenv tiktoken
```

Set your OpenAI API key in the environment. In PowerShell, for the current terminal session:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Alternatively, create a local `.env` file containing `OPENAI_API_KEY=your-api-key`. The `.env` file is excluded from Git; do not commit API keys.

## Run

```powershell
python agents.py
python tokenizer.py
```

`agents.py` makes an API request and requires a valid API key and network access. `tokenizer.py` runs locally after installing its dependency.

## Practice Checklist

- [ ] Create a virtual environment and install the project dependencies inside it.
- [ ] Record the Python version used for a successful run.
- [ ] Add a requirements file for the direct dependencies.
- [ ] Check installed package versions with pip freeze.
- [ ] Document how to activate the virtual environment in PowerShell.
- [ ] Document how to deactivate the virtual environment.
- [ ] Add a note explaining why the API key must remain private.
- [ ] Try loading the API key from the process environment without a .env file.
- [ ] Confirm that the local .env file stays untracked.
- [ ] Move the model name into a clearly named configuration variable.
- [ ] Try a different prompt and compare the response.
- [ ] Print only the response text instead of the full response object.
- [ ] Inspect the response metadata returned by the API.
- [ ] Measure the elapsed time for one API request.
- [ ] Handle a missing API key with a clear error message.
- [ ] Handle a network failure without printing sensitive data.
- [ ] Add a request timeout and document its value.
- [ ] Compare concise and detailed prompts for the same question.
- [ ] Ask the model for a response in a fixed number of sentences.
- [ ] Ask the model to return a short numbered list.
- [ ] Compare two phrasings of the same question.
- [ ] Save a sample response to a local file excluded from Git.
- [ ] Try a prompt that asks for a definition and an example.
- [ ] Record the number of input tokens for a sample prompt.
- [ ] Compare token counts for short and long prompts.
- [ ] Compare token counts for plain text and punctuation-heavy text.
- [ ] Try tokenizing a string that contains a newline.
- [ ] Try tokenizing a string that contains a tab character.
- [ ] Try tokenizing a string that contains non-English text.
- [ ] Compare token counts for a word and its plural form.
- [ ] Compare token counts for a word and a related word with a prefix.
- [ ] Inspect how leading spaces affect tokenization.
- [ ] Inspect how repeated spaces affect tokenization.
- [ ] Compare tokenization of a URL and ordinary prose.
- [ ] Compare tokenization of a date in two different formats.
- [ ] Compare tokenization of a number and its comma-separated form.
- [ ] Print decoded token pieces with their token IDs side by side.
- [ ] Join decoded token pieces and compare them with the original input.
- [ ] Try encoding an empty string.
- [ ] Try encoding a string containing only whitespace.
- [ ] Compare the model-specific encoding with an explicit encoding name.
- [ ] Check what happens when an unsupported model name is supplied.
- [ ] Wrap the token-count example in a reusable function.
- [ ] Add a function that returns token IDs without printing them.
- [ ] Separate example input text from tokenization logic.
- [ ] Add a command-line option for supplying sample text.
- [ ] Print a helpful message when no command-line text is supplied.
- [ ] Move repeated output formatting into a small helper function.
- [ ] Add type annotations to a small helper function.
- [ ] Add a module docstring describing the API example.
- [ ] Add a module docstring describing the tokenizer example.
- [ ] Use main functions so the examples can be imported safely.
- [ ] Add the standard main-module guard to an example script.
- [ ] Add a test for token counting an empty string.
- [ ] Add a test for token counting ordinary text.
- [ ] Add a test for token counting punctuation-heavy text.
- [ ] Mock the API client in a unit test instead of making a live request.
- [ ] Test the response formatting helper with a sample response.
- [ ] Test the missing-key error path without calling the API.
- [ ] Document which example requires network access.
- [ ] Document which example can run fully offline.
- [ ] Add a short troubleshooting note for package import errors.
- [ ] Add a short troubleshooting note for authentication failures.
- [ ] Add a short troubleshooting note for connection failures.
- [ ] Check that error output does not reveal the API key.
- [ ] Keep generated output files out of version control.
- [ ] Review ignored paths before committing local environment files.
- [ ] Add an example prompt that requests a beginner-friendly explanation.
- [ ] Add an example prompt that requests a concise technical explanation.
- [ ] Compare responses from two supported model choices.
- [ ] Read the current model documentation before changing the model name.
- [ ] Record the date when an API behavior is verified.
- [ ] Add a note that API responses can change over time.
- [ ] Try requesting structured output for a small example.
- [ ] Validate structured output before using its fields.
- [ ] Try a multi-turn conversation using the documented API pattern.
- [ ] Keep conversation history separate from the API key configuration.
- [ ] Add a simple limit to the length of sample input text.
- [ ] Check how token counts grow as sample input length increases.
- [ ] Compare a repeated phrase with a phrase containing varied words.
- [ ] Try tokenizing a short code snippet.
- [ ] Try tokenizing a small JSON string.
- [ ] Compare a JSON string with an equivalent plain-language sentence.
- [ ] Add a note explaining that token IDs are not word IDs.
- [ ] Add a note explaining that one word may use multiple tokens.
- [ ] Check for trailing whitespace in example strings.
- [ ] Use consistent spacing around assignment operators in the examples.
- [ ] Choose descriptive names for example variables.
- [ ] Keep example prompts short enough to inspect easily.
- [ ] Separate configuration from the prompt text.
- [ ] Avoid printing the entire client configuration.
- [ ] Use a fresh virtual environment to verify the setup steps.
- [ ] Run both scripts after installing the documented dependencies.
- [ ] Verify the tokenizer output is repeatable for unchanged input.
- [ ] Review the README commands in a new PowerShell session.
- [ ] Check the Git status before recording generated experiment output.
- [ ] Review the final checklist and remove any item that no longer applies.
- [ ] Compare the documented setup steps with the commands in the repository.
- [ ] Re-run the tokenizer example after changing its sample input.
- [ ] Keep the practice examples small enough to run and review independently.
- [ ] Compare the first and last token IDs for several sample strings.
- [ ] Compare estimated prompt tokens with the API usage metadata.
- [ ] Review the current pricing documentation before estimating request cost.
- [ ] Try a short sample input that contains accented characters.
- [ ] Try a short sample input that contains emoji characters.
- [ ] Compare truncating long input with splitting it into smaller chunks.
- [ ] Check that decoded token pieces reconstruct the input in the expected order.
- [ ] Inspect the request ID when diagnosing an API error.
- [ ] Handle rate-limit responses using the current API guidance.
- [ ] Check the API documentation before changing retry behavior.
- [ ] Add a maximum output length to a response experiment.
- [ ] Compare a complete response with a streaming response.
- [ ] Keep API request prompts separate from response formatting.
- [ ] Validate required fields when experimenting with structured output.
- [ ] Test response handling with an empty or missing text field.
- [ ] Avoid logging sample prompts that may contain private information.
- [ ] Keep live API requests out of automated tests by default.
- [ ] Add a repeatable sample input for comparing tokenizer changes.
- [ ] Check how punctuation changes token boundaries in a fixed sentence.
- [ ] Document any assumptions used when estimating token costs.
- [ ] Compare tokenization before and after trimming outer whitespace.
- [ ] Inspect token IDs for a single short word.
- [ ] Decode the token sequence for a single short word.
- [ ] Compare two lengths of a single short word.
- [ ] Check encode-decode round-tripping for a single short word.
- [ ] Record token boundaries found in a single short word.
- [ ] Try normalized and unnormalized forms of a single short word.
- [ ] Compare repeated and unique variants of a single short word.
- [ ] Document an observed tokenizer behavior for a single short word.
- [ ] Build a reproducible fixture using a single short word.
- [ ] Count tokens in an example with a two-word phrase.
- [ ] Inspect token IDs for a two-word phrase.
- [ ] Decode the token sequence for a two-word phrase.
- [ ] Compare two lengths of a two-word phrase.
- [ ] Check encode-decode round-tripping for a two-word phrase.
- [ ] Record token boundaries found in a two-word phrase.
- [ ] Try normalized and unnormalized forms of a two-word phrase.
- [ ] Compare repeated and unique variants of a two-word phrase.
- [ ] Document an observed tokenizer behavior for a two-word phrase.
- [ ] Build a reproducible fixture using a two-word phrase.
- [ ] Count tokens in an example with leading whitespace.
- [ ] Inspect token IDs for leading whitespace.
- [ ] Decode the token sequence for leading whitespace.
- [ ] Compare two lengths of leading whitespace.
- [ ] Check encode-decode round-tripping for leading whitespace.
- [ ] Record token boundaries found in leading whitespace.
- [ ] Try normalized and unnormalized forms of leading whitespace.
- [ ] Compare repeated and unique variants of leading whitespace.
- [ ] Document an observed tokenizer behavior for leading whitespace.
- [ ] Build a reproducible fixture using leading whitespace.
- [ ] Count tokens in an example with trailing whitespace.
- [ ] Inspect token IDs for trailing whitespace.
- [ ] Decode the token sequence for trailing whitespace.
- [ ] Compare two lengths of trailing whitespace.
- [ ] Check encode-decode round-tripping for trailing whitespace.
- [ ] Record token boundaries found in trailing whitespace.
- [ ] Try normalized and unnormalized forms of trailing whitespace.
- [ ] Compare repeated and unique variants of trailing whitespace.
- [ ] Document an observed tokenizer behavior for trailing whitespace.
- [ ] Build a reproducible fixture using trailing whitespace.
- [ ] Count tokens in an example with repeated internal spaces.
- [ ] Inspect token IDs for repeated internal spaces.
- [ ] Decode the token sequence for repeated internal spaces.
- [ ] Compare two lengths of repeated internal spaces.
- [ ] Check encode-decode round-tripping for repeated internal spaces.
- [ ] Record token boundaries found in repeated internal spaces.
- [ ] Try normalized and unnormalized forms of repeated internal spaces.
- [ ] Compare repeated and unique variants of repeated internal spaces.
- [ ] Document an observed tokenizer behavior for repeated internal spaces.
- [ ] Build a reproducible fixture using repeated internal spaces.
- [ ] Count tokens in an example with a punctuation sequence.
- [ ] Inspect token IDs for a punctuation sequence.
- [ ] Decode the token sequence for a punctuation sequence.
- [ ] Compare two lengths of a punctuation sequence.
- [ ] Check encode-decode round-tripping for a punctuation sequence.
- [ ] Record token boundaries found in a punctuation sequence.
- [ ] Try normalized and unnormalized forms of a punctuation sequence.
- [ ] Compare repeated and unique variants of a punctuation sequence.
- [ ] Document an observed tokenizer behavior for a punctuation sequence.
- [ ] Build a reproducible fixture using a punctuation sequence.
- [ ] Count tokens in an example with a question ending in a question mark.
- [ ] Inspect token IDs for a question ending in a question mark.
- [ ] Decode the token sequence for a question ending in a question mark.
- [ ] Compare two lengths of a question ending in a question mark.
- [ ] Check encode-decode round-tripping for a question ending in a question mark.
- [ ] Record token boundaries found in a question ending in a question mark.
- [ ] Try normalized and unnormalized forms of a question ending in a question mark.
- [ ] Compare repeated and unique variants of a question ending in a question mark.
- [ ] Document an observed tokenizer behavior for a question ending in a question mark.
- [ ] Build a reproducible fixture using a question ending in a question mark.
- [ ] Count tokens in an example with a decimal number.
- [ ] Inspect token IDs for a decimal number.
- [ ] Decode the token sequence for a decimal number.
- [ ] Compare two lengths of a decimal number.
- [ ] Check encode-decode round-tripping for a decimal number.
- [ ] Record token boundaries found in a decimal number.
- [ ] Try normalized and unnormalized forms of a decimal number.
- [ ] Compare repeated and unique variants of a decimal number.
- [ ] Document an observed tokenizer behavior for a decimal number.
- [ ] Build a reproducible fixture using a decimal number.
- [ ] Count tokens in an example with a comma-separated integer.
- [ ] Inspect token IDs for a comma-separated integer.
- [ ] Decode the token sequence for a comma-separated integer.
- [ ] Compare two lengths of a comma-separated integer.
- [ ] Check encode-decode round-tripping for a comma-separated integer.
- [ ] Record token boundaries found in a comma-separated integer.
- [ ] Try normalized and unnormalized forms of a comma-separated integer.
- [ ] Compare repeated and unique variants of a comma-separated integer.
- [ ] Document an observed tokenizer behavior for a comma-separated integer.
- [ ] Build a reproducible fixture using a comma-separated integer.
- [ ] Count tokens in an example with an ISO-formatted date.
- [ ] Inspect token IDs for an ISO-formatted date.
- [ ] Decode the token sequence for an ISO-formatted date.
- [ ] Compare two lengths of an ISO-formatted date.
- [ ] Check encode-decode round-tripping for an ISO-formatted date.
- [ ] Record token boundaries found in an ISO-formatted date.
- [ ] Try normalized and unnormalized forms of an ISO-formatted date.
- [ ] Compare repeated and unique variants of an ISO-formatted date.
- [ ] Document an observed tokenizer behavior for an ISO-formatted date.
- [ ] Build a reproducible fixture using an ISO-formatted date.
- [ ] Count tokens in an example with a URL path.
- [ ] Inspect token IDs for a URL path.
- [ ] Decode the token sequence for a URL path.
- [ ] Compare two lengths of a URL path.
- [ ] Check encode-decode round-tripping for a URL path.
- [ ] Record token boundaries found in a URL path.
- [ ] Try normalized and unnormalized forms of a URL path.
- [ ] Compare repeated and unique variants of a URL path.
- [ ] Document an observed tokenizer behavior for a URL path.
- [ ] Build a reproducible fixture using a URL path.
- [ ] Count tokens in an example with email-shaped sample text.
- [ ] Inspect token IDs for email-shaped sample text.
- [ ] Decode the token sequence for email-shaped sample text.
- [ ] Compare two lengths of email-shaped sample text.
- [ ] Check encode-decode round-tripping for email-shaped sample text.
- [ ] Record token boundaries found in email-shaped sample text.
- [ ] Try normalized and unnormalized forms of email-shaped sample text.
- [ ] Compare repeated and unique variants of email-shaped sample text.
- [ ] Document an observed tokenizer behavior for email-shaped sample text.
- [ ] Build a reproducible fixture using email-shaped sample text.
- [ ] Count tokens in an example with a snake_case identifier.
- [ ] Inspect token IDs for a snake_case identifier.
- [ ] Decode the token sequence for a snake_case identifier.
- [ ] Compare two lengths of a snake_case identifier.
- [ ] Check encode-decode round-tripping for a snake_case identifier.
- [ ] Record token boundaries found in a snake_case identifier.
- [ ] Try normalized and unnormalized forms of a snake_case identifier.
- [ ] Compare repeated and unique variants of a snake_case identifier.
- [ ] Document an observed tokenizer behavior for a snake_case identifier.
- [ ] Build a reproducible fixture using a snake_case identifier.
- [ ] Count tokens in an example with a camelCase identifier.
- [ ] Inspect token IDs for a camelCase identifier.
- [ ] Decode the token sequence for a camelCase identifier.
- [ ] Compare two lengths of a camelCase identifier.
- [ ] Check encode-decode round-tripping for a camelCase identifier.
- [ ] Record token boundaries found in a camelCase identifier.
- [ ] Try normalized and unnormalized forms of a camelCase identifier.
- [ ] Compare repeated and unique variants of a camelCase identifier.
- [ ] Document an observed tokenizer behavior for a camelCase identifier.
- [ ] Build a reproducible fixture using a camelCase identifier.
- [ ] Count tokens in an example with a short Python expression.
- [ ] Inspect token IDs for a short Python expression.
- [ ] Decode the token sequence for a short Python expression.
- [ ] Compare two lengths of a short Python expression.
- [ ] Check encode-decode round-tripping for a short Python expression.
- [ ] Record token boundaries found in a short Python expression.
- [ ] Try normalized and unnormalized forms of a short Python expression.
- [ ] Compare repeated and unique variants of a short Python expression.
- [ ] Document an observed tokenizer behavior for a short Python expression.
- [ ] Build a reproducible fixture using a short Python expression.
- [ ] Count tokens in an example with a small JSON object.
- [ ] Inspect token IDs for a small JSON object.
- [ ] Decode the token sequence for a small JSON object.
- [ ] Compare two lengths of a small JSON object.
- [ ] Check encode-decode round-tripping for a small JSON object.
- [ ] Record token boundaries found in a small JSON object.
- [ ] Try normalized and unnormalized forms of a small JSON object.
- [ ] Compare repeated and unique variants of a small JSON object.
- [ ] Document an observed tokenizer behavior for a small JSON object.
- [ ] Build a reproducible fixture using a small JSON object.
- [ ] Count tokens in an example with a Markdown heading.
- [ ] Inspect token IDs for a Markdown heading.
- [ ] Decode the token sequence for a Markdown heading.
- [ ] Compare two lengths of a Markdown heading.
- [ ] Check encode-decode round-tripping for a Markdown heading.
- [ ] Record token boundaries found in a Markdown heading.
- [ ] Try normalized and unnormalized forms of a Markdown heading.
- [ ] Compare repeated and unique variants of a Markdown heading.
- [ ] Document an observed tokenizer behavior for a Markdown heading.
- [ ] Build a reproducible fixture using a Markdown heading.
- [ ] Count tokens in an example with newline-separated text.
- [ ] Inspect token IDs for newline-separated text.
- [ ] Decode the token sequence for newline-separated text.
- [ ] Compare two lengths of newline-separated text.
- [ ] Check encode-decode round-tripping for newline-separated text.
- [ ] Record token boundaries found in newline-separated text.
- [ ] Try normalized and unnormalized forms of newline-separated text.
- [ ] Compare repeated and unique variants of newline-separated text.
- [ ] Document an observed tokenizer behavior for newline-separated text.
- [ ] Build a reproducible fixture using newline-separated text.
- [ ] Count tokens in an example with accented text.
- [ ] Inspect token IDs for accented text.
- [ ] Decode the token sequence for accented text.
- [ ] Compare two lengths of accented text.