# Home Assistant OmniRoute integration

A custom Home Assistant integration for OmniRoute, an OpenAI-compatible model gateway.

## Features

- Conversation agent with model discovery from `/v1/models`.
- Home Assistant Assist tool calling, using the selected model's OpenAI-compatible chat-completions endpoint.
- AI Task `generate_data` support, including structured JSON output.
- Optional image and PDF attachments, subject to the selected OmniRoute model and route capabilities.
- Connection health tracking and automatic recovery checks.

## Install

Install with HACS by adding this repository as a custom integration, or install it manually:

1. Clone or download this repository.
2. Copy `custom_components/omniroute` into your Home Assistant configuration directory under `custom_components/omniroute`.
3. Restart Home Assistant.
4. Go to **Settings → Devices & services → Add integration** and select **OmniRoute**.

For manual installation, download the repository and copy `custom_components/omniroute` as shown above.

## Configure

Enter the URL of your OmniRoute server and an API key that can access `/v1/models`, then create a Conversation agent or AI Task subentry and select a model exposed by that key.

Home Assistant must be able to reach the configured URL directly. For a different OmniRoute server, replace the default URL with that server's base URL; `/v1` is appended if omitted.

## Requirements

- Home Assistant 2025.9 or newer.
- OmniRoute API key and access to the OpenAI-compatible `/v1/models` and `/v1/chat/completions` endpoints.
- The selected route/model must support any requested tool calls, attachments, or structured outputs.

## Upstream template and license

The implementation is adapted from the HACS LiteLLM custom component by Luis Malves, itself derived from Home Assistant Core PR [#172960](https://github.com/home-assistant/core/pull/172960). The LiteLLM template is licensed under Apache-2.0; see [LICENSE](LICENSE). This integration uses the server URL and API key you provide.
