# Codex 手册（Markdown）（5/6）

[全书目录](../CATALOG.md) · [上一章 · Codex 手册（Markdown）](codex-manual--part-4.md) · [下一章 · Codex 手册（Markdown）](codex-manual--part-6.md)

<details>
<summary>本章目录</summary>

- [Customization, Skills, Rules, MCP, and Integrations](#section-1660)

</details>

<a name="section-1660"></a>

## Customization, Skills, Rules, MCP, and Integrations

<a id="customization-and-tooling"></a>

How to shape Codex behavior with instructions, skills, prompts, MCP, and external integrations.

<a name="section-1661"></a>

### Add UI to your MCP server

Source: [Add UI to your MCP server](https://developers.openai.com/plugins/build/chatgpt-ui.md)

<a name="section-1662"></a>

#### Overview

Custom UI is optional. Add it when a plugin use case requires people to
inspect, compare, edit, confirm, or navigate structured information. Keep the
MCP tools useful without a component so ChatGPT and Codex can complete the
workflow without UI.

The MCP server returns UI resources for selected tools. Components run inside
an iframe in ChatGPT, communicate with the host through the MCP Apps bridge
(JSON-RPC over `postMessage`), and render alongside the conversation. The open
MCP Apps standard lets the UI run across compatible hosts.

<a name="section-1663"></a>

#### Start with MCP Apps

ChatGPT implements the open [MCP Apps
standard](https://modelcontextprotocol.io/docs/extensions/apps) for UI returned
by an MCP server. MCP Apps defines how your server associates tools with UI
resources and how the iframe communicates with its host.

For new UI:

1. Declare the UI resource with `_meta.ui.resourceUri`.
2. Use the `ui/*` JSON-RPC bridge over `postMessage` for initialization,
   notifications, tool calls, messages, and model-visible context.
3. Keep tools useful without UI so the model can complete the workflow in
   clients that do not render components.

This standards-first foundation lets the same UI run in ChatGPT and other
compatible MCP Apps hosts.

When you're ready to implement the standard, use the [MCP Apps
specification](https://modelcontextprotocol.io/docs/extensions/apps).

For sidebar apps, file viewers, and richer forms, see
[Extensions](https://developers.openai.com/plugins/build/extensions).

<a name="section-1664"></a>

#### Layer on ChatGPT extensions

After the MCP Apps flow works, use `window.openai` only for capabilities that
the shared specification does not cover. These optional extensions can improve
the experience in ChatGPT without making them part of the portable UI
foundation.

<a name="section-1665"></a>

#### Prefer shared fields and methods

Use the MCP Apps field or method whenever the shared specification covers the
capability:

| Goal                         | MCP Apps standard                               | ChatGPT compatibility alias         |
| ---------------------------- | ----------------------------------------------- | ----------------------------------- |
| Link a tool to a UI resource | `_meta.ui.resourceUri`                          | `_meta["openai/outputTemplate"]`    |
| Receive tool input           | `ui/initialize` + `ui/notifications/tool-input` | `window.openai.toolInput`           |
| Receive tool results         | `ui/notifications/tool-result`                  | `window.openai.toolOutput`          |
| Call a tool from the UI      | `tools/call`                                    | `window.openai.callTool`            |
| Send a follow-up message     | `ui/message`                                    | `window.openai.sendFollowUpMessage` |

The compatibility aliases remain available for existing integrations. New UI
should use the shared fields and bridge methods in the middle column.

Examples include:

- Instant Checkout with `window.openai.requestCheckout`.
- ChatGPT file handling with `window.openai.uploadFile`,
  `window.openai.selectFiles`, and `window.openai.getFileDownloadUrl`.
- Host-controlled modals with `window.openai.requestModal`.
- Widget-state persistence with `window.openai.widgetState` and
  `window.openai.setWidgetState`.

Feature-detect each extension and provide a fallback when practical:

```typescript
const openai = typeof window !== "undefined" ? window.openai : undefined;

if (openai?.requestModal) {
  await openai.requestModal({
    template: "ui://widget/details.html",
  });
} else {
  document.body.textContent = "This host does not support modals.";
}
```

Avoid branching on a host or product name. Test for the capability your UI
needs.

For extension signatures and examples, see the [`window.openai` component
bridge reference](https://developers.openai.com/plugins/reference#windowopenai-component-bridge).

<a name="section-1666"></a>

#### Optional OpenAI component library

The
[`@openai/apps-sdk-ui`](https://openai.github.io/apps-sdk-ui/) component
library provides ready-made buttons, cards, input controls, and layout
primitives that match ChatGPT's container. Use it when you want consistent
styling without rebuilding base components.

You can also explore the [UI examples repository on
GitHub](https://github.com/openai/openai-apps-sdk-examples).

<a name="section-1667"></a>

#### Choose a presentation

Start with inline UI and request more space only when the workflow needs it.
Choose the smallest presentation that lets people understand the result or
complete the task.

<a name="section-1668"></a>

#### Inline card

Use an inline card for a focused result, confirmation, or small set of actions.
Keep it self-contained and avoid deep navigation.

<a name="section-1669"></a>

#### Inline carousel

Use an inline carousel when people need to scan and choose from a small set of
similar, visually rich options.

<a name="section-1670"></a>

#### fullscreen

Use fullscreen for rich tasks that need more room, such as maps, editing
canvases, or detailed browsing. Design the experience to work with ChatGPT's
composer, which remains available in fullscreen.

<a name="section-1671"></a>

#### Picture-in-picture

Use picture-in-picture for an ongoing activity that should remain visible while
the conversation continues, such as a live session, game, or video.

For detailed layout, interaction, visual design, and accessibility guidance,
see [UI guidelines](https://developers.openai.com/plugins/concepts/ui-guidelines).

<a name="section-1672"></a>

#### Separate data processing from UI rendering

<a name="section-1673"></a>

#### Decoupled pattern

If you attach a widget template to every tool call, ChatGPT can re-render your
iframe too often. A better pattern is to separate data-processing tools from
render tools:

- **Data tools** fetch, compute, or mutate data and return only tool results.
- **Render tools** take final data and return the widget template.

This allows the model to apply its intelligence to data it fetched before
choosing to render UI to the user, making it much more likely that it will
accomplish the user's specific expressed goal.

This pattern is part of the MCP Apps architecture.

In practice, many UI integrations use this split:

- **Search/fetch tools (data-first):** Return IDs plus metadata with no widget
  template attached.
- **Render tools (for example, `render_listings_widget`):** Take a prepared list
  of IDs and render the widget.

Only the render tool should include `_meta.ui.resourceUri`.

<a name="section-1674"></a>

#### Decoupled call flow

Recommended call flow:

1. The model calls the data tool (for example, `roll_dice`).
2. The model receives `structuredContent` from the data tool.
3. The model calls the render tool with that data.
4. The widget renders once with final, model-checked context.

<a name="section-1675"></a>

#### Example: Real estate follow-up queries

Suppose your plugin shows listing cards and a map, but your server-side `search` tool
only supports broad filters (city, price, beds, baths) and cannot filter by
school zone.

If a user asks, “Which of these are in the Richmond Primary School zone?”
decoupling helps:

1. `search` runs broadly and returns candidate listing IDs plus metadata.
2. The model refines that candidate set for the follow-up question.
3. The model calls `render_listings_widget` with only the filtered IDs.
4. The widget renders the final filtered set.

Best practices:

- Keep data tools reusable. Return complete `structuredContent` for chaining.
- Keep render tools focused on presentation. Don't mix business logic into the
  render handler.
- State the dependency in the render tool description (for example, “Always
  call `roll_dice` first”).
- Keep reruns intentional. Let the UI call data tools directly for local
  interactions like “Re-roll,” without remounting the widget.

<a name="section-1676"></a>

#### Decoupled example

For Go, use `github.com/modelcontextprotocol/go-sdk/mcp` at version `v1.8.0`. Install `esbuild` and `@modelcontextprotocol/ext-apps` with your browser dependencies. Bundle the browser component below with `npm exec -- esbuild dice-widget.ts --bundle --format=esm --outfile=dice-widget.js`, then run the Go server from that directory.

For the Ruby server, install the `mcp` gem at version `1.10.0`. Build the browser component as described below, then run the server from the project directory.

Example (decoupled dice tools):

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod/v3";
import { build } from "esbuild";
import { fileURLToPath } from "node:url";

const TEMPLATE_URI = "ui://widget/dice.html";

const server = new McpServer(
  { name: "Decoupled dice", version: "1.0.0" },
  { capabilities: { tools: {} } }
);

// Bundle the same browser source that is type-checked and tested directly.
const widgetBundle = await build({
  entryPoints: [fileURLToPath(new URL("./dice-widget.ts", import.meta.url))],
  bundle: true,
  format: "esm",
  platform: "browser",
  write: false,
});
const widgetScript = widgetBundle.outputFiles[0].text.replace(
  /<\/script/gi,
  "<\\/script"
);
const widgetHtml = `<!doctype html><html lang="en"><meta charset="utf-8"><title>Dice widget</title><body><script type="module">${widgetScript}</script></body></html>`;

server.registerResource("dice-widget", TEMPLATE_URI, {}, async () => ({
  contents: [
    {
      uri: TEMPLATE_URI,
      mimeType: "text/html;profile=mcp-app",
      text: widgetHtml,
      _meta: { ui: { prefersBorder: true } },
    },
  ],
}));

// 1) Data tool: no output template, returns chainable structuredContent.
server.registerTool(
  "roll_dice",
  {
    title: "Roll dice",
    description: "Roll an N-sided die and return { sides, value }.",
    inputSchema: { sides: z.number().int().min(2) },
    outputSchema: {
      sides: z.number().int().min(2),
      value: z.number().int().min(1),
    },
    _meta: {
      "openai/toolInvocation/invoking": "Rolling…",
      "openai/toolInvocation/invoked": "Rolled.",
    },
  },
  async ({ sides }) => {
    const value = 1 + Math.floor(Math.random() * sides);
    return {
      structuredContent: { sides, value },
      content: [{ type: "text", text: `Rolled ${value} on ${sides} sides.` }],
    };
  }
);

// 2) Render tool: owns the template and requires data from roll_dice.
server.registerTool(
  "render_dice_widget",
  {
    title: "Render dice widget",
    description:
      "Render the dice widget from roll data. First call roll_dice, then pass its sides and value to this tool.",
    inputSchema: {
      sides: z.number().int().min(2),
      value: z.number().int().min(1),
    },
    outputSchema: {
      sides: z.number().int().min(2),
      value: z.number().int().min(1),
    },
    _meta: {
      ui: { resourceUri: TEMPLATE_URI },
      "openai/toolInvocation/invoking": "Rendering…",
      "openai/toolInvocation/invoked": "Rendered.",
    },
  },
  async ({ sides, value }) => ({
    structuredContent: { sides, value },
    content: [
      {
        type: "text",
        text: `Showing a ${sides}-sided roll: ${value}.`,
      },
    ],
  })
);

export default server;
```

```python
# From src/content/platform/python-examples, after installing TypeScript dependencies
# ../typescript-examples/node_modules/.bin/esbuild \
#   ../typescript-examples/apps-sdk-chatgpt-ui/dice-widget.ts \
#   --bundle --format=esm --outfile=dice-widget.js
import re
from pathlib import Path
from secrets import randbelow
from typing import Any

import uvicorn
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.lowlevel.helper_types import ReadResourceContents
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import AnyUrl
from starlette.applications import Starlette
from starlette.routing import Route

server = Server("Decoupled dice", version="1.0.0")
RESOURCE_URI = "ui://widget/dice.html"
MIME_TYPE = "text/html;profile=mcp-app"


def component_html() -> str:
    script = Path("dice-widget.js").read_text(encoding="utf-8")
    script = re.sub(r"</script", lambda _: r"<\/script", script, flags=re.IGNORECASE)
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<title>Dice</title><body><div id="root"></div>'
        '<script type="module">' + script + "</script></body></html>"
    )


@server.list_resources()
async def list_resources() -> list[types.Resource]:
    return [types.Resource(uri=AnyUrl(RESOURCE_URI), name="widget", mimeType=MIME_TYPE)]


@server.read_resource()
async def read_resource(uri: AnyUrl) -> list[ReadResourceContents]:
    if str(uri) != RESOURCE_URI:
        raise ValueError("Unknown component resource")
    return [ReadResourceContents(content=component_html(), mime_type=MIME_TYPE)]


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    sides = {"type": "integer", "minimum": 2, "maximum": 2147483647}
    return [
        types.Tool(
            name="roll_dice",
            description="Roll a die without opening a widget.",
            inputSchema={
                "type": "object",
                "properties": {"sides": sides},
                "required": ["sides"],
            },
        ),
        types.Tool(
            name="render_dice_widget",
            description="Show a previously rolled die.",
            inputSchema={
                "type": "object",
                "properties": {
                    "sides": sides,
                    "value": {"type": "integer", "minimum": 1},
                },
                "required": ["sides", "value"],
            },
            _meta={"ui": {"resourceUri": RESOURCE_URI}},
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> types.CallToolResult:
    if name not in {"roll_dice", "render_dice_widget"}:
        raise ValueError("Unknown tool")
    sides = arguments.get("sides")
    if type(sides) is not int or not 2 <= sides <= 2147483647:
        raise ValueError("sides must be an integer between 2 and 2147483647")
    if name == "roll_dice":
        value = randbelow(sides) + 1
    else:
        value = arguments.get("value")
        if type(value) is not int or not 1 <= value <= sides:
            raise ValueError("value must be an integer between 1 and sides")
    return types.CallToolResult(
        content=[], structuredContent={"sides": sides, "value": value}
    )


# For an HTTPS tunnel, stop this server and append your tunnel's exact
# hostname to allowed_hosts below, for example "your-tunnel.ngrok.app".
# Use only the hostname, without https://, a path, or a wildcard. Keep the
# loopback entries for local testing. Update the hostname if the tunnel changes.
# Restart from src/content/platform/python-examples with:
# python apps-sdk-chatgpt-ui/decoupled.py
# Connect ChatGPT to the tunnel's HTTPS URL with /mcp appended.
# Keep allowed_origins restricted to trusted browser origins. ChatGPT's server
# connection does not require adding the tunnel URL to allowed_origins.
# Keep DNS-rebinding protection enabled; other hostnames must stay rejected.
sessions = StreamableHTTPSessionManager(
    server,
    json_response=True,
    stateless=True,
    security_settings=TransportSecuritySettings(
        allowed_hosts=["127.0.0.1:*", "localhost:*"],
        allowed_origins=["http://localhost:6274", "http://127.0.0.1:6274"],
    ),
)


class McpEndpoint:
    async def __call__(self, scope, receive, send):
        await sessions.handle_request(scope, receive, send)


app = Starlette(
    lifespan=lambda app: sessions.run(),
    routes=[Route("/mcp", McpEndpoint(), methods=["GET", "POST", "DELETE"])],
)


if __name__ == "__main__":
    # Fail before transport startup if the required built browser asset is missing.
    component_html()
    uvicorn.run(app, host="127.0.0.1", port=3000)
```

```go
package main

import (
	"context"
	"fmt"
	"github.com/modelcontextprotocol/go-sdk/mcp"
	"log"
	"math/rand/v2"
	"os"
	"regexp"
)

type rollInput struct {
	Sides int `json:"sides"`
}
type die struct {
	Sides int `json:"sides"`
	Value int `json:"value"`
}

func main() {
	server := mcp.NewServer(&mcp.Implementation{Name: "Decoupled dice", Version: "1.0.0"}, nil)
	mcp.AddTool(server, &mcp.Tool{Name: "roll_dice", Description: "Roll a die without opening a widget.", InputSchema: map[string]any{"type": "object", "properties": map[string]any{"sides": map[string]any{"type": "integer", "minimum": 2}}, "required": []string{"sides"}}}, func(_ context.Context, _ *mcp.CallToolRequest, input rollInput) (*mcp.CallToolResult, die, error) {
		return &mcp.CallToolResult{Content: []mcp.Content{}}, die{Sides: input.Sides, Value: rand.IntN(input.Sides) + 1}, nil
	})
	mcp.AddTool(server, &mcp.Tool{Name: "render_dice_widget", Description: "Show a previously rolled die.", Meta: mcp.Meta{"ui": map[string]any{"resourceUri": "ui://widget/dice.html"}}, InputSchema: map[string]any{"type": "object", "properties": map[string]any{"sides": map[string]any{"type": "integer", "minimum": 2}, "value": map[string]any{"type": "integer", "minimum": 1}}, "required": []string{"sides", "value"}}}, func(_ context.Context, _ *mcp.CallToolRequest, input die) (*mcp.CallToolResult, die, error) {
		if input.Value > input.Sides {
			return nil, die{}, fmt.Errorf("value exceeds the die's sides")
		}
		return &mcp.CallToolResult{Content: []mcp.Content{}}, input, nil
	})
	// Build the browser component first, then run from the project root.
	script, err := os.ReadFile("dice-widget.js")
	if err != nil {
		log.Fatal(err)
	}
	escaped := regexp.MustCompile(`(?i)</script`).ReplaceAllLiteralString(string(script), `<\/script`)
	html := `<!doctype html><html lang="en"><meta charset="utf-8"><title>Dice</title><body><div id="root"></div><script type="module">` + escaped + `</script></body></html>`
	server.AddResource(&mcp.Resource{URI: "ui://widget/dice.html", Name: "widget", MIMEType: "text/html;profile=mcp-app"}, func(context.Context, *mcp.ReadResourceRequest) (*mcp.ReadResourceResult, error) {
		return &mcp.ReadResourceResult{Contents: []*mcp.ResourceContents{{URI: "ui://widget/dice.html", MIMEType: "text/html;profile=mcp-app", Text: html}}}, nil
	})
	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpStatelessServerFeatures;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.HttpServletStatelessServerTransport;
import io.modelcontextprotocol.spec.McpSchema;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ThreadLocalRandom;

// UI asset build from src/content/platform/java-examples:
// ../typescript-examples/node_modules/.bin/esbuild \
//   ../typescript-examples/apps-sdk-chatgpt-ui/dice-widget.ts \
//   --bundle --format=esm --outfile=dice-widget.js
public final class AppsSdkDecoupledDice {
  public static void main(String[] args) throws Exception {
    var mapper = new JacksonMcpJsonMapper(JsonMapper.builder().build());
    // Build the existing TypeScript component first; run from the asset directory.
    String script = Files.readString(Path.of("dice-widget.js"));
    script =
        script.replaceAll("(?i)</script", java.util.regex.Matcher.quoteReplacement("<\\/script"));
    String html =
        "<!doctype html><html lang=\"en\"><meta charset=\"utf-8\">"
            + "<title>Dice</title><body><div id=\"root\"></div><script type=\"module\">"
            + script
            + "</script></body></html>";
    var transport =
        HttpServletStatelessServerTransport.builder()
            .jsonMapper(mapper)
            .messageEndpoint("/mcp")
            .securityValidator(
                DefaultServerTransportSecurityValidator.builder()
                    .allowedHosts(List.of("localhost:*", "127.0.0.1:*"))
                    .allowedOrigins(List.of("http://localhost:6274", "http://127.0.0.1:6274"))
                    .build())
            .build();
    var resource =
        McpSchema.Resource.builder()
            .name("widget")
            .uri("ui://widget/dice.html")
            .mimeType("text/html;profile=mcp-app")
            .build();
    var builder =
        McpServer.sync(transport)
            .serverInfo("Decoupled dice", "1.0.0")
            .capabilities(
                McpSchema.ServerCapabilities.builder().tools(false).resources(false, false).build())
            .resources(
                new McpStatelessServerFeatures.SyncResourceSpecification(
                    resource,
                    (exchange, request) ->
                        new McpSchema.ReadResourceResult(
                            List.of(
                                new McpSchema.TextResourceContents(
                                    resource.uri(), resource.mimeType(), html)))));
    String rollSchema =
"""
{
  "type": "object",
  "properties": {
    "sides": {
      "type": "integer",
      "minimum": 2,
      "maximum": 2147483647
    }
  },
  "required": [
    "sides"
  ]
}
""";
    String renderSchema =
"""
{
  "type": "object",
  "properties": {
    "sides": {
      "type": "integer",
      "minimum": 2,
      "maximum": 2147483647
    },
    "value": {
      "type": "integer",
      "minimum": 1
    }
  },
  "required": [
    "sides",
    "value"
  ]
}
""";
    builder.toolCall(
        McpSchema.Tool.builder()
            .name("roll_dice")
            .description("Roll a die without opening a widget.")
            .inputSchema(mapper, rollSchema)
            .build(),
        (exchange, request) -> diceResult(request.arguments(), false));
    builder.toolCall(
        McpSchema.Tool.builder()
            .name("render_dice_widget")
            .description("Show a previously rolled die.")
            .inputSchema(mapper, renderSchema)
            .meta(Map.of("ui", Map.of("resourceUri", resource.uri())))
            .build(),
        (exchange, request) -> diceResult(request.arguments(), true));
    var server = builder.build();
    var httpServer = new org.eclipse.jetty.server.Server();
    var connector = new org.eclipse.jetty.server.ServerConnector(httpServer);
    connector.setHost("127.0.0.1");
    connector.setPort(3000);
    httpServer.addConnector(connector);
    var context = new org.eclipse.jetty.ee10.servlet.ServletContextHandler();
    context.setContextPath("/");
    context.addServlet(new org.eclipse.jetty.ee10.servlet.ServletHolder(transport), "/mcp");
    httpServer.setHandler(context);
    try {
      httpServer.start();
      httpServer.join();
    } finally {
      try {
        server.closeGracefully().block();
      } finally {
        httpServer.stop();
      }
    }
  }

  private static int positiveInteger(Object value) {
    if (!(value instanceof Number number)) return -1;
    double numeric = number.doubleValue();
    if (!Double.isFinite(numeric)
        || numeric != Math.rint(numeric)
        || numeric < 1
        || numeric > Integer.MAX_VALUE) return -1;
    return (int) numeric;
  }

  private static McpSchema.CallToolResult diceResult(
      Map<String, Object> arguments, boolean render) {
    int sides = positiveInteger(arguments.get("sides"));
    if (sides < 2)
      return McpSchema.CallToolResult.builder()
          .isError(true)
          .addTextContent("sides must be an integer between 2 and 2147483647")
          .build();
    int value =
        render
            ? positiveInteger(arguments.get("value"))
            : ThreadLocalRandom.current().nextInt(sides) + 1;
    if (value < 1 || value > sides)
      return McpSchema.CallToolResult.builder()
          .isError(true)
          .addTextContent("value must be an integer between 1 and sides")
          .build();
    return McpSchema.CallToolResult.builder()
        .content(List.of())
        .structuredContent(Map.of("sides", sides, "value", value))
        .isError(false)
        .build();
  }
}
```

```csharp
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Http;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

// From ../typescript-examples, run npm ci, then
// npx --no-install esbuild apps-sdk-chatgpt-ui/dice-widget.ts --bundle --format=esm \
//   --outfile=../dotnet-examples/dice-widget.js
// Run this program from the dotnet-examples directory.
string script = await File.ReadAllTextAsync("dice-widget.js");
script = Regex.Replace(script, "</script", _ => "<\\/script", RegexOptions.IgnoreCase);
string html = "<!doctype html><html lang=\"en\"><meta charset=\"utf-8\">"
    + "<title>Dice</title><body><div id=\"root\"></div><script type=\"module\">"
    + script + "</script></body></html>";
const string resourceUri = "ui://widget/dice.html";
const string mimeType = "text/html;profile=mcp-app";
WebApplicationBuilder builder = WebApplication.CreateBuilder();
builder.WebHost.UseUrls("http://127.0.0.1:3000");
builder.Logging.ClearProviders();
builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new Implementation { Name = "Decoupled dice", Version = "1.0.0" };
})
.WithHttpTransport(options => options.Stateless = true)
.WithListToolsHandler((_, _) => ValueTask.FromResult(new ListToolsResult
{
    Tools =
    [
        new Tool
        {
            Name = "roll_dice",
            Description = "Roll a die without opening a widget.",
            InputSchema = JsonSerializer.Deserialize<JsonElement>("""
                {"type":"object","properties":{"sides":{"type":"integer","minimum":2,"maximum":2147483647}},"required":["sides"]}
                """),
        },
        new Tool
        {
            Name = "render_dice_widget",
            Description = "Show a previously rolled die.",
            InputSchema = JsonSerializer.Deserialize<JsonElement>("""
                {"type":"object","properties":{"sides":{"type":"integer","minimum":2,"maximum":2147483647},"value":{"type":"integer","minimum":1}},"required":["sides","value"]}
                """),
            Meta = new JsonObject { ["ui"] = new JsonObject { ["resourceUri"] = resourceUri } },
        },
    ],
}))
.WithCallToolHandler((request, _) =>
{
    var parameters = request.Params ?? throw new ArgumentException("Missing tool parameters");
    if (parameters.Name is not ("roll_dice" or "render_dice_widget"))
    {
        throw new ArgumentException("Unknown tool");
    }
    var arguments = parameters.Arguments;
    if (arguments is null || !arguments.TryGetValue("sides", out var sidesJson)
        || sidesJson.ValueKind != JsonValueKind.Number || !sidesJson.TryGetInt32(out int sides) || sides < 2)
    {
        return ValueTask.FromResult(Error("sides must be an integer between 2 and 2147483647"));
    }
    int value;
    if (parameters.Name == "roll_dice")
    {
        value = Random.Shared.Next(sides) + 1;
    }
    else if (!arguments.TryGetValue("value", out var valueJson)
        || valueJson.ValueKind != JsonValueKind.Number || !valueJson.TryGetInt32(out value) || value < 1 || value > sides)
    {
        return ValueTask.FromResult(Error("value must be an integer between 1 and sides"));
    }
    return ValueTask.FromResult(new CallToolResult
    {
        Content = [],
        StructuredContent = JsonSerializer.SerializeToElement(new { sides, value }),
    });
})
.WithListResourcesHandler((_, _) => ValueTask.FromResult(new ListResourcesResult
{
    Resources = [new Resource { Uri = resourceUri, Name = "widget", MimeType = mimeType }],
}))
.WithReadResourceHandler((request, _) =>
{
    if (request.Params?.Uri != resourceUri) throw new ArgumentException("Unknown component resource");
    return ValueTask.FromResult(new ReadResourceResult
    {
        Contents = [new TextResourceContents
        {
            Uri = resourceUri,
            MimeType = mimeType,
            Text = html,
        }],
    });
});
WebApplication app = builder.Build();
app.Use(async (context, next) =>
{
    if (context.Request.Host.Host is not ("localhost" or "127.0.0.1"))
    {
        context.Response.StatusCode = StatusCodes.Status421MisdirectedRequest;
        return;
    }
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 && (origin.Count != 1 || origin[0] is not
        ("http://localhost:6274" or "http://127.0.0.1:6274")))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    context.Response.Headers.Vary = "Origin";
    if (origin.Count == 1)
    {
        context.Response.Headers.AccessControlAllowOrigin = origin[0];
        context.Response.Headers.AccessControlExposeHeaders = "Mcp-Session-Id";
    }
    if (HttpMethods.IsOptions(context.Request.Method))
    {
        context.Response.Headers.AccessControlAllowMethods = "GET, POST, DELETE, OPTIONS";
        context.Response.Headers.AccessControlAllowHeaders =
            "Content-Type, Mcp-Session-Id, Mcp-Protocol-Version";
        context.Response.StatusCode = StatusCodes.Status204NoContent;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");

await using (app)
{
    await app.RunAsync();
}

static CallToolResult Error(string message) => new()
{
    IsError = true,
    Content = [new TextContentBlock { Text = message }],
};
```

```ruby
require "mcp"

class RollDice < MCP::Tool
  tool_name "roll_dice"
  description "Roll a die without opening a widget."
  input_schema(
    properties: {
      sides: {
        type: "integer",
        minimum: 2
      }
    }, required: ["sides"]
  )

  def self.call(sides:, server_context:)
    MCP::Tool::Response.new(
      [], structured_content: {
        sides: sides,
        value: rand(1..sides)
      }
    )
  end
end

class RenderDiceWidget < MCP::Tool
  tool_name "render_dice_widget"
  description "Show a previously rolled die."
  input_schema(
    properties: {
      sides: {
        type: "integer",
        minimum: 2
      },
      value: {
        type: "integer",
        minimum: 1
      }
    },
    required: ["sides", "value"]
  )
  meta(ui: { resourceUri: "ui://widget/dice.html" })

  def self.call(sides:, value:, server_context:)
    if value > sides
      return MCP::Tool::Response.new(
        [
          {
            type: "text",
            text: "Value exceeds the die's sides."
          }
        ], error: true
      )
    end

    MCP::Tool::Response.new(
      [], structured_content: {
        sides: sides,
        value: value
      }
    )
  end
end

# Build the browser component first, then run this server from the project root.
script = File.read("dice-widget.js").gsub(%r{</script}i) { '<\/script' }
html = '<!doctype html><html lang="en"><meta charset="utf-8">' \
       '<title>Dice</title><body><div id="root"></div>' \
       "<script type=\"module\">#{script}</script></body></html>"
resource = MCP::Resource.define(uri: "ui://widget/dice.html", name: "widget", mime_type: "text/html;profile=mcp-app") do
  [
    MCP::Resource::TextContents.new(
      uri: "ui://widget/dice.html", mime_type: "text/html;profile=mcp-app", text: html
    )
  ]
end

server = MCP::Server.new(
  name: "Decoupled dice", version: "1.0.0", tools: [RollDice, RenderDiceWidget],
  resources: [
    resource
  ]
)
MCP::Server::Transports::StdioTransport.new(server).open
```

Install `esbuild` with the server dependencies, then save this browser code as
`dice-widget.ts` beside the server file:

```typescript
import { App } from "@modelcontextprotocol/ext-apps";

const container = document.createElement("div");
container.style.cssText = "font-family: system-ui; padding: 8px;";
const resultLine = document.createElement("div");
resultLine.style.cssText = "font-size: 20px; margin-bottom: 6px;";
const output = document.createElement("span");
output.id = "out";
output.textContent = "—";
resultLine.append("Result: ", output);
const rerollButton = document.createElement("button");
rerollButton.id = "reroll";
rerollButton.textContent = "Re-roll";
rerollButton.disabled = true;
container.append(resultLine, rerollButton);
document.body.append(container);

const app = new App({ name: "Dice widget", version: "1.0.0" });
let latestInput: Record<string, unknown> = {};
let latestOutput: Record<string, unknown> = {};

function render(result: Record<string, unknown>) {
  latestOutput = result;
  output.textContent = String(result.value ?? "—");
}

app.ontoolinput = ({ arguments: input }) => {
  latestInput = input ?? {};
};
app.ontoolresult = (result) => {
  render(result.structuredContent ?? {});
};

// Call the data tool without remounting the widget.
rerollButton.onclick = async () => {
  const candidate = latestOutput.sides ?? latestInput.sides;
  const sides =
    typeof candidate === "number" &&
    Number.isInteger(candidate) &&
    candidate >= 2
      ? candidate
      : 6;
  const next = await app.callServerTool({
    name: "roll_dice",
    arguments: { sides },
  });
  if (next.structuredContent) render(next.structuredContent);
};

await app.connect();
rerollButton.disabled = false;
```

For Ruby, bundle `dice-widget.ts` into `dice-widget.js` with `npm exec -- esbuild dice-widget.ts --bundle --format=esm --outfile=dice-widget.js`. Install `esbuild` and `@modelcontextprotocol/ext-apps` with your browser dependencies. The Ruby server reads that compiled file.

<a name="section-1677"></a>

#### Manage state

UI from an MCP server works with three kinds of state:

| State type                        | Owner                          | Lifetime                             | Examples                                 |
| --------------------------------- | ------------------------------ | ------------------------------------ | ---------------------------------------- |
| **Business data (authoritative)** | MCP server or external service | Long-lived                           | Tasks, tickets, documents                |
| **UI state (ephemeral)**          | UI instance                    | Active UI instance                   | Selected row, expanded panel, sort order |
| **Cross-session state (durable)** | Storage you control            | Cross-session and cross-conversation | Saved filters, view mode, workspace      |

Keep each value with the system that owns it. The UI should render
authoritative data from tool results and layer temporary presentation state on
top.

```text
MCP server or external service
│
├── Authoritative business data
│
▼
UI
│
├── Ephemeral presentation state
│
└── Rendered view = business data + UI state
```

<a name="section-1678"></a>

#### Keep business data on the server

Business data is the source of truth. Do not store it only in the UI. When a
user takes an action:

1. The UI calls an MCP tool.
2. The server validates the request and updates the data.
3. The server returns the updated authoritative snapshot.
4. The UI renders the snapshot while preserving compatible presentation
   state.

Return enough structured content for both the model and UI to understand the
new state. This also lets the conversation remain useful if the UI cannot
load.

<a name="section-1679"></a>

#### Keep temporary UI state in the UI

Use framework state for values that only affect presentation, such as a
selected item, open panel, or draft filter. Each rendered UI instance has its
own state.

When the model needs to know about a selection or staged edit, send that
information through `ui/update-model-context`. This is the portable MCP Apps
mechanism for updating model-visible context.

ChatGPT also provides optional widget-scoped persistence:

- Read the current snapshot from `window.openai.widgetState`.
- Write a new snapshot with `window.openai.setWidgetState(state)`.

`setWidgetState` is synchronous. Call it after each meaningful UI-state change;
there is nothing to `await`.

```tsx
import { useState } from "react";

export function TaskList({
  tasks,
}: {
  tasks: { id: string; title: string }[];
}) {
  const [state, setState] = useState(
    window.openai?.widgetState ?? { selectedId: null }
  );

  function selectTask(selectedId: string) {
    const nextState = { ...state, selectedId };
    setState(nextState);
    window.openai?.setWidgetState?.(nextState);
  }

  return (
    <ul>
      {tasks.map((task) => (
        <li key={task.id}>
          <button
            type="button"
            aria-pressed={state.selectedId === task.id}
            onClick={() => selectTask(task.id)}
          >
            {task.title}
          </button>
        </li>
      ))}
    </ul>
  );
}
```

Widget state belongs to one rendered UI instance. Do not use it as the source
of truth for business data or as durable storage.

<a name="section-1680"></a>

#### Make images visible to the model

For UI that works with images, use the structured widget-state shape:

- `modelContent`: Text or JSON the model should see.
- `privateContent`: UI-only state the model should not see.
- `imageIds`: File IDs the model should receive on later turns.

```tsx
const selectedFiles = await window.openai.selectFiles();

window.openai.setWidgetState({
  modelContent: "Review the currently selected images.",
  privateContent: {
    currentView: "image-viewer",
    filters: ["crop", "sharpen"],
  },
  imageIds: selectedFiles.map((file) => file.fileId),
});
```

Only include file IDs uploaded with `window.openai.uploadFile`, selected with
`window.openai.selectFiles`, received through tool input file parameters, or
returned through tool result file references.

<a name="section-1681"></a>

#### Store cross-session state on your server

Store preferences and data that must survive across conversations, devices, or
sessions in storage you control. Authenticate the user so the MCP server can
map each request to the correct account.

When you add durable storage:

- Keep latency low enough for interactive UI.
- Protect private data with server-side authorization.
- Plan for data residency and compliance requirements.
- Apply rate limits to traffic from retries or concurrent UI instances.
- Version stored objects so you can migrate them without breaking existing
  conversations.

Avoid `localStorage` for core state. UI runs in an isolated iframe, and browser
storage does not provide a reliable cross-device or cross-session data layer.

<a name="section-1682"></a>

#### Scaffold the component project

Now that you understand the MCP Apps bridge (and optional ChatGPT extensions),
it’s time to scaffold your component project.

As best practice, keep the component code separate from your server logic. A common layout is:

```text
plugin-ui/
  server/            # MCP server (Python or Node)
  web/               # Component bundle source
    package.json
    tsconfig.json
    src/component.tsx
    dist/component.js   # Build output
```

Create the project and install dependencies (Node 18+ recommended):

```bash
cd plugin-ui/web
npm init -y
npm install react@^19 react-dom@^19
npm install -D typescript esbuild
```

If your component requires drag-and-drop, charts, or other libraries, add them now. Keep the dependency set lean to reduce bundle size.

<a name="section-1683"></a>

#### Author the React component

Your entry file should mount a component into a `root` element and render from
the latest tool result delivered over the MCP Apps bridge (for example,
`ui/notifications/tool-result`).

The [examples page](https://developers.openai.com/plugins/build/examples) includes sample UI, such as the Pizzaz list of
pizza restaurants.

<a name="section-1684"></a>

#### Explore the Pizzaz component gallery

The [UI examples](https://developers.openai.com/plugins/build/examples) include example components. Treat them as blueprints when shaping your own UI:

- **Pizzaz List:** Ranked card list with favorites and call-to-action buttons.

- **Pizzaz Carousel:** Embla-powered horizontal scroller that demonstrates media-heavy layouts.

- **Pizzaz Map:** Mapbox integration with fullscreen inspector and host state sync.

- **Pizzaz Album:** Stacked gallery view built for deep dives on a single place.

- **Pizzaz Video:** Scripted player with overlays and fullscreen controls.

Each example shows how to bundle assets, wire host APIs, and structure state for real conversations. Copy the one closest to your use case and adapt the data layer for your tool responses.

<a name="section-1685"></a>

#### React helper hooks

A small helper to subscribe to `ui/notifications/tool-result`:

```tsx
import { useEffect, useState } from "react";

type ToolResult = { structuredContent?: unknown } | null;

export function useToolResult() {
  const [toolResult, setToolResult] = useState<ToolResult>(null);

  useEffect(() => {
    const onMessage = (event: MessageEvent) => {
      if (event.source !== window.parent) return;
      const message = event.data;
      if (!message || message.jsonrpc !== "2.0") return;
      if (message.method !== "ui/notifications/tool-result") return;
      setToolResult(message.params ?? null);
    };

    window.addEventListener("message", onMessage, { passive: true });
    return () => window.removeEventListener("message", onMessage);
  }, []);

  return toolResult;
}
```

Render from `toolResult?.structuredContent`, and treat it as untrusted input.

<a name="section-1686"></a>

#### Widget localization

The host mirrors the locale to `document.documentElement.lang`. Use that locale
to load translations and format dates/numbers. Run `npm install react-intl`
in the `web/` directory before using this example:

```tsx
import { IntlProvider, FormattedMessage } from "react-intl";

const messages: Record<string, Record<string, string>> = {
  "en-US": { greeting: "Hello" },
  "es-ES": { greeting: "Hola" },
};

export function PluginUI() {
  const locale = document.documentElement.lang || "en-US";
  return (
    <IntlProvider
      locale={locale}
      messages={messages[locale] ?? messages["en-US"]}
    >
      <FormattedMessage id="greeting" defaultMessage="Hello" />
    </IntlProvider>
  );
}
```

<a name="section-1687"></a>

#### Bundle for the iframe

Once you finish writing your React component, you can build it into a single JavaScript module that the server can inline:

```json
// package.json
{
  "scripts": {
    "build": "esbuild src/component.tsx --bundle --format=esm --jsx=automatic --outfile=dist/component.js"
  }
}
```

Run `npm run build` to produce `dist/component.js`. If esbuild complains about missing dependencies, confirm you ran `npm install` in the `web/` directory and that your imports match installed package names (for example, `@react-dnd/html5-server-side` vs `react-dnd-html5-server-side`).

<a name="section-1688"></a>

#### Embed the component in the server response

Expose the component as an MCP resource with the MCP Apps UI MIME type
(`text/html;profile=mcp-app`). If you use
`@modelcontextprotocol/ext-apps/server`, prefer `RESOURCE_MIME_TYPE` instead of
embedding the string:

```typescript
import {
  registerAppResource,
  RESOURCE_MIME_TYPE,
} from "@modelcontextprotocol/ext-apps/server";
import { readFileSync } from "node:fs";

const component = readFileSync("web/dist/component.js", "utf8");

registerAppResource(
  server,
  "project-board",
  "ui://project-board/v1.html",
  {},
  async () => ({
    contents: [
      {
        uri: "ui://project-board/v1.html",
        mimeType: RESOURCE_MIME_TYPE,
        text: `<div id="root"></div><script type="module">${component}</script>`,
        _meta: {
          ui: {
            prefersBorder: true,
            domain: "https://example.com",
            csp: {
              connectDomains: ["https://api.example.com"],
              resourceDomains: ["https://static.example.com"],
            },
          },
        },
      },
    ],
  })
);
```

```python
# From src/content/platform/python-examples, after installing TypeScript dependencies
# ../typescript-examples/node_modules/.bin/esbuild \
#   ../typescript-examples/apps-sdk-chatgpt-ui/keep-temporary-ui-state-in-the-ui.tsx \
#   --bundle --format=esm --outfile=web/dist/component.js
import re
from pathlib import Path
from typing import Any

import uvicorn
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.lowlevel.helper_types import ReadResourceContents
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import AnyUrl
from starlette.applications import Starlette
from starlette.routing import Route

server = Server("docs-example", version="1.0.0")
RESOURCE_URI = "ui://project-board/v1.html"
MIME_TYPE = "text/html;profile=mcp-app"


def component_html() -> str:
    script = Path("web/dist/component.js").read_text(encoding="utf-8")
    script = re.sub(r"</script", lambda _: r"<\/script", script, flags=re.IGNORECASE)
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<title>Project board</title><body><div id="root"></div>'
        '<script type="module">' + script + "</script></body></html>"
    )


@server.list_resources()
async def list_resources() -> list[types.Resource]:
    return [types.Resource(uri=AnyUrl(RESOURCE_URI), name="widget", mimeType=MIME_TYPE)]


@server.read_resource()
async def read_resource(uri: AnyUrl) -> list[ReadResourceContents]:
    if str(uri) != RESOURCE_URI:
        raise ValueError("Unknown component resource")
    return [
        ReadResourceContents(
            content=component_html(),
            mime_type=MIME_TYPE,
            meta={
                "ui": {
                    "prefersBorder": True,
                    "domain": "https://example.com",
                    "csp": {
                        "connectDomains": ["https://api.example.com"],
                        "resourceDomains": ["https://static.example.com"],
                    },
                }
            },
        )
    ]


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="open_project_board",
            title="Open project board",
            inputSchema={"type": "object", "properties": {}},
            _meta={"ui": {"resourceUri": RESOURCE_URI}},
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> types.CallToolResult:
    if name != "open_project_board":
        raise ValueError("Unknown tool")
    return types.CallToolResult(
        content=[
            types.TextContent(
                type="text", text="Review the tasks in the project board."
            )
        ]
    )


# For an HTTPS tunnel, stop this server and append your tunnel's exact
# hostname to allowed_hosts below, for example "your-tunnel.ngrok.app".
# Use only the hostname, without https://, a path, or a wildcard. Keep the
# loopback entries for local testing. Update the hostname if the tunnel changes.
# Restart from src/content/platform/python-examples with:
# python apps-sdk-chatgpt-ui/embed-the-component-in-the-server-response.py
# Connect ChatGPT to the tunnel's HTTPS URL with /mcp appended.
# Keep allowed_origins restricted to trusted browser origins. ChatGPT's server
# connection does not require adding the tunnel URL to allowed_origins.
# Keep DNS-rebinding protection enabled; other hostnames must stay rejected.
sessions = StreamableHTTPSessionManager(
    server,
    json_response=True,
    stateless=True,
    security_settings=TransportSecuritySettings(
        allowed_hosts=["127.0.0.1:*", "localhost:*"],
        allowed_origins=["http://localhost:6274", "http://127.0.0.1:6274"],
    ),
)


class McpEndpoint:
    async def __call__(self, scope, receive, send):
        await sessions.handle_request(scope, receive, send)


app = Starlette(
    lifespan=lambda app: sessions.run(),
    routes=[Route("/mcp", McpEndpoint(), methods=["GET", "POST", "DELETE"])],
)


if __name__ == "__main__":
    # Fail before transport startup if the required built browser asset is missing.
    component_html()
    uvicorn.run(app, host="127.0.0.1", port=3000)
```

```go
package main

import (
	"context"
	"log"
	"os"
	"regexp"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

func main() {
	server := mcp.NewServer(&mcp.Implementation{Name: "docs-example", Version: "1.0.0"}, nil)
	mcp.AddTool(server, &mcp.Tool{Name: "open_project_board", Title: "Open project board", Meta: mcp.Meta{"ui": map[string]any{"resourceUri": "ui://project-board/v1.html"}}}, func(context.Context, *mcp.CallToolRequest, struct{}) (*mcp.CallToolResult, any, error) {
		return &mcp.CallToolResult{Content: []mcp.Content{&mcp.TextContent{Text: "Review the tasks in the project board."}}}, nil, nil
	})
	// Build the browser component first, then run from the project root.
	script, err := os.ReadFile("web/dist/component.js")
	if err != nil {
		log.Fatal(err)
	}
	escaped := regexp.MustCompile(`(?i)</script`).ReplaceAllLiteralString(string(script), `<\/script`)
	html := `<!doctype html><html lang="en"><meta charset="utf-8"><title>Project board</title><body><div id="root"></div><script type="module">` + escaped + `</script></body></html>`
	server.AddResource(&mcp.Resource{URI: "ui://project-board/v1.html", Name: "widget", MIMEType: "text/html;profile=mcp-app"}, func(context.Context, *mcp.ReadResourceRequest) (*mcp.ReadResourceResult, error) {
		return &mcp.ReadResourceResult{Contents: []*mcp.ResourceContents{{URI: "ui://project-board/v1.html", MIMEType: "text/html;profile=mcp-app", Text: html, Meta: mcp.Meta{"ui": map[string]any{"prefersBorder": true, "domain": "https://example.com", "csp": map[string]any{"connectDomains": []string{"https://api.example.com"}, "resourceDomains": []string{"https://static.example.com"}}}}}}}, nil
	})
	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpStatelessServerFeatures;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.HttpServletStatelessServerTransport;
import io.modelcontextprotocol.spec.McpSchema;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;

// UI asset build from src/content/platform/java-examples:
// ../typescript-examples/node_modules/.bin/esbuild \
//   ../typescript-examples/apps-sdk-chatgpt-ui/keep-temporary-ui-state-in-the-ui.tsx \
//   --bundle --format=esm --outfile=web/dist/component.js
public final class AppsSdkProjectBoard {
  public static void main(String[] args) throws Exception {
    var mapper = new JacksonMcpJsonMapper(JsonMapper.builder().build());
    // Build the existing TypeScript component first; run from the asset directory.
    String script = Files.readString(Path.of("web/dist/component.js"));
    script =
        script.replaceAll("(?i)</script", java.util.regex.Matcher.quoteReplacement("<\\/script"));
    String html =
        "<!doctype html><html lang=\"en\"><meta charset=\"utf-8\">"
            + "<title>Project board</title><body><div id=\"root\"></div><script type=\"module\">"
            + script
            + "</script></body></html>";
    var transport =
        HttpServletStatelessServerTransport.builder()
            .jsonMapper(mapper)
            .messageEndpoint("/mcp")
            .securityValidator(
                DefaultServerTransportSecurityValidator.builder()
                    .allowedHosts(List.of("localhost:*", "127.0.0.1:*"))
                    .allowedOrigins(List.of("http://localhost:6274", "http://127.0.0.1:6274"))
                    .build())
            .build();
    var resource =
        McpSchema.Resource.builder()
            .name("widget")
            .uri("ui://project-board/v1.html")
            .mimeType("text/html;profile=mcp-app")
            .build();
    var builder =
        McpServer.sync(transport)
            .serverInfo("docs-example", "1.0.0")
            .capabilities(
                McpSchema.ServerCapabilities.builder().tools(false).resources(false, false).build())
            .resources(
                new McpStatelessServerFeatures.SyncResourceSpecification(
                    resource,
                    (exchange, request) ->
                        new McpSchema.ReadResourceResult(
                            List.of(
                                new McpSchema.TextResourceContents(
                                    resource.uri(),
                                    resource.mimeType(),
                                    html,
                                    Map.of(
                                        "ui",
                                        Map.of(
                                            "prefersBorder",
                                            true,
                                            "domain",
                                            "https://example.com",
                                            "csp",
                                            Map.of(
                                                "connectDomains",
                                                    List.of("https://api.example.com"),
                                                "resourceDomains",
                                                    List.of("https://static.example.com")))))))));
    builder.toolCall(
        McpSchema.Tool.builder()
            .name("open_project_board")
            .title("Open project board")
            .inputSchema(mapper, "{\"type\":\"object\",\"properties\":{}}")
            .meta(Map.of("ui", Map.of("resourceUri", resource.uri())))
            .build(),
        (exchange, request) ->
            McpSchema.CallToolResult.builder()
                .addTextContent("Review the tasks in the project board.")
                .isError(false)
                .build());
    var server = builder.build();
    var httpServer = new org.eclipse.jetty.server.Server();
    var connector = new org.eclipse.jetty.server.ServerConnector(httpServer);
    connector.setHost("127.0.0.1");
    connector.setPort(3000);
    httpServer.addConnector(connector);
    var context = new org.eclipse.jetty.ee10.servlet.ServletContextHandler();
    context.setContextPath("/");
    context.addServlet(new org.eclipse.jetty.ee10.servlet.ServletHolder(transport), "/mcp");
    httpServer.setHandler(context);
    try {
      httpServer.start();
      httpServer.join();
    } finally {
      try {
        server.closeGracefully().block();
      } finally {
        httpServer.stop();
      }
    }
  }
}
```

```csharp
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Http;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

// From ../typescript-examples, run npm ci, then
// npx --no-install esbuild apps-sdk-chatgpt-ui/keep-temporary-ui-state-in-the-ui.tsx --bundle --format=esm \
//   --outfile=../dotnet-examples/web/dist/component.js
// Run this program from the dotnet-examples directory.
string script = await File.ReadAllTextAsync("web/dist/component.js");
script = Regex.Replace(script, "</script", _ => "<\\/script", RegexOptions.IgnoreCase);
string html = "<!doctype html><html lang=\"en\"><meta charset=\"utf-8\">"
    + "<title>Project board</title><body><div id=\"root\"></div><script type=\"module\">"
    + script + "</script></body></html>";
const string resourceUri = "ui://project-board/v1.html";
const string mimeType = "text/html;profile=mcp-app";
WebApplicationBuilder builder = WebApplication.CreateBuilder();
builder.WebHost.UseUrls("http://127.0.0.1:3000");
builder.Logging.ClearProviders();
builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new Implementation { Name = "docs-example", Version = "1.0.0" };
})
.WithHttpTransport(options => options.Stateless = true)
.WithListToolsHandler((_, _) => ValueTask.FromResult(new ListToolsResult
{
    Tools =
    [
        new Tool
        {
            Name = "open_project_board",
            Title = "Open project board",
            InputSchema = JsonSerializer.SerializeToElement(new { type = "object", properties = new { } }),
            Meta = new JsonObject { ["ui"] = new JsonObject { ["resourceUri"] = resourceUri } },
        },
    ],
}))
.WithCallToolHandler((request, _) =>
{
    if (request.Params?.Name != "open_project_board")
    {
        throw new ArgumentException("Unknown tool");
    }
    return ValueTask.FromResult(new CallToolResult
    {
        Content = [new TextContentBlock { Text = "Review the tasks in the project board." }],
    });
})
.WithListResourcesHandler((_, _) => ValueTask.FromResult(new ListResourcesResult
{
    Resources = [new Resource { Uri = resourceUri, Name = "widget", MimeType = mimeType }],
}))
.WithReadResourceHandler((request, _) =>
{
    if (request.Params?.Uri != resourceUri) throw new ArgumentException("Unknown component resource");
    return ValueTask.FromResult(new ReadResourceResult
    {
        Contents = [new TextResourceContents
        {
            Uri = resourceUri,
            MimeType = mimeType,
            Text = html,
            Meta = new JsonObject
            {
                ["ui"] = new JsonObject
                {
                    ["prefersBorder"] = true,
                    ["domain"] = "https://example.com",
                    ["csp"] = new JsonObject
                    {
                        ["connectDomains"] = new JsonArray("https://api.example.com"),
                        ["resourceDomains"] = new JsonArray("https://static.example.com"),
                    },
                },
            },
        }],
    });
});
WebApplication app = builder.Build();
app.Use(async (context, next) =>
{
    if (context.Request.Host.Host is not ("localhost" or "127.0.0.1"))
    {
        context.Response.StatusCode = StatusCodes.Status421MisdirectedRequest;
        return;
    }
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 && (origin.Count != 1 || origin[0] is not
        ("http://localhost:6274" or "http://127.0.0.1:6274")))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    context.Response.Headers.Vary = "Origin";
    if (origin.Count == 1)
    {
        context.Response.Headers.AccessControlAllowOrigin = origin[0];
        context.Response.Headers.AccessControlExposeHeaders = "Mcp-Session-Id";
    }
    if (HttpMethods.IsOptions(context.Request.Method))
    {
        context.Response.Headers.AccessControlAllowMethods = "GET, POST, DELETE, OPTIONS";
        context.Response.Headers.AccessControlAllowHeaders =
            "Content-Type, Mcp-Session-Id, Mcp-Protocol-Version";
        context.Response.StatusCode = StatusCodes.Status204NoContent;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");

await using (app)
{
    await app.RunAsync();
}
```

```ruby
require "mcp"

class OpenProjectBoard < MCP::Tool
  tool_name "open_project_board"
  title "Open project board"
  input_schema(properties: {})
  meta(ui: { resourceUri: "ui://project-board/v1.html" })

  def self.call(server_context:)
    MCP::Tool::Response.new(
      [
        {
          type: "text",
          text: "Review the tasks in the project board."
        }
      ]
    )
  end
end

# Build the browser component first, then run this server from the project root.
script = File.read("web/dist/component.js").gsub(%r{</script}i) { '<\/script' }
html = '<!doctype html><html lang="en"><meta charset="utf-8">' \
       '<title>Project board</title><body><div id="root"></div>' \
       "<script type=\"module\">#{script}</script></body></html>"
resource = MCP::Resource.define(uri: "ui://project-board/v1.html", name: "widget", mime_type: "text/html;profile=mcp-app") do
  [
    MCP::Resource::TextContents.new(
      uri: "ui://project-board/v1.html", mime_type: "text/html;profile=mcp-app", text: html,
      meta: {
        ui: {
          prefersBorder: true,

          domain: "https://example.com",
          csp: {
            connectDomains: ["https://api.example.com"],
            resourceDomains: ["https://static.example.com"]
          }
        }
      }
    )
  ]
end

server = MCP::Server.new(
  name: "docs-example", version: "1.0.0", tools: [OpenProjectBoard], resources: [resource]
)
MCP::Server::Transports::StdioTransport.new(server).open
```

For Go, use `github.com/modelcontextprotocol/go-sdk/mcp` at version `v1.8.0`. Build `web/dist/component.js` in the preceding steps, then run the Go server from the project root.

For Ruby, install the `mcp` gem at version `1.10.0` and run the server from the project root after building `web/dist/component.js` in the preceding steps.

Associate the resource URI with only the tools that should render the
component. For broader MCP Apps compatibility, use `_meta.ui.resourceUri`.
ChatGPT also honors `_meta["openai/outputTemplate"]` as a compatibility alias.

Treat the resource URI as a cache key. When you make a breaking change to the
HTML, JavaScript, or CSS, publish a new URI and update every tool that
references it.

<a name="section-1689"></a>

#### Widget origins

ChatGPT hosts widget HTML in a sandbox. For remote MCP apps registered with
ChatGPT, the generated widget origin has this form:

```text
https://mcp-endpoint-<hash>.web-sandbox.oaiusercontent.com
```

`` is the first 32 lowercase hexadecimal characters of the SHA-256 hash of
the exact configured MCP server URL, encoded as UTF-8. The hash step does not
normalize the URL. A different path, trailing slash, or query string produces a
different origin. App registrations that use the same exact endpoint share the
same generated origin. MCP servers configured directly in Codex Desktop use
registration-based widget origins instead.

During the [widget origin migration](https://developers.openai.com/plugins/guides/widget-origin-migration), a
widget can still use an origin derived from its declared domain. Inspect
`data-mcp-app-origin-generated` on the widget host wrapper to find the generated
origin. This attribute contains the full origin and can differ from the active
iframe origin until the app migrates. It is outside the HTML supplied by the widget.

Keep `_meta.ui.domain` or its compatibility alias,
`_meta["openai/widgetDomain"]`, set to your app's domain. ChatGPT uses this
metadata for features such as **Open in app** and link handling. After migration,
it no longer selects the widget sandbox subdomain. Do not replace it with the
generated origin. Domain metadata is still required when submitting a plugin
with UI; see the [resource metadata reference](https://developers.openai.com/plugins/reference#component-resource-meta-fields).

When an origin changes, `localStorage` and IndexedDB data from the previous
origin are not available at the new origin. Keep durable data on your backend
and let the widget initialize with empty browser storage. If you change the
configured MCP endpoint, update dependent origin allowlists before switching.

<a name="section-1690"></a>

#### Content security policy (CSP)

Declare the exact domains the component connects to or loads resources from:

- `connectDomains` for API requests.
- `resourceDomains` for scripts, styles, images, and other assets.
- `frameDomains` only when the component must embed specific iframe origins.

These widget CSP fields allow destinations. They do not configure the CORS
response headers for your API or an embedded page's `frame-ancestors` policy.
If your API uses CORS, it must allow the widget origin. An embedded page's
`frame-ancestors` directive in its `Content-Security-Policy` response header
must allow every ancestor origin, including the widget sandbox and ChatGPT. See the [migration guide](https://developers.openai.com/plugins/guides/widget-origin-migration#update-embedded-pages-that-use-frame-ancestors)
for an example and verification steps.

Nested frames are blocked by default. Keep each allowlist as narrow as possible.
The plugin review process checks the declared policy against the UI behavior.

Plugins with UI can embed pages from their MCP server’s own registrable domain, including full existing editors and admin interfaces. For example, a server at `https://api.example.com/mcp` can embed `https://app.example.com`: both use the registrable domain `example.com`. Separate tenants on a shared hosting service count as different domains; using the same hosting provider does not establish ownership.

Declare each required iframe origin in the resource CSP using `_meta.ui.csp.frameDomains` (or the legacy `_meta["openai/widgetCSP"].frame_domains`). For third-party domains, iframe embeds should be limited to cases where the embedded experience is essential.

You must still provide a justification [when submitting a plugin that uses iframes](https://developers.openai.com/plugins/deploy/submission#complete-review-information). Explain what each embedded page does, why the plugin embeds it, and who controls its domain. Iframe use can require additional review or escalation and may lead to slower approval or rejection if the content cannot be assessed. Sharing the MCP server’s domain does not guarantee approval.

All other plugin requirements still apply to embedded pages, including the [checkout](https://developers.openai.com/plugins/plugin-guidelines#5.3) and [privacy](https://developers.openai.com/plugins/plugin-guidelines#4) requirements.

Component UI templates are the recommended path for production.

During development you can rebuild the component bundle whenever your React code changes and hot-reload the server.

<a name="section-1691"></a>

#### Offer checkout in your UI

If you want to offer users the ability to check out through your plugin's UI
flows, use the component to present products, prices, terms, and payment choices
before confirmation. Keep the underlying catalog and order tools useful without
UI, then choose an external checkout flow or, when available, an embedded
payment option.

<a name="section-1692"></a>

#### Use external checkout by default

External checkout is the recommended and generally available approach. Link
from the component to a merchant-hosted checkout flow on your own domain,
where you handle:

- Pricing and payment collection.
- Taxes, discounts, and fees.
- Shipping and fulfillment.
- Refunds, support, and compliance.

Current approval is limited to plugins for physical-goods purchases. Do not
offer other commerce categories unless OpenAI has explicitly enabled them for
your plugin.

<a name="section-1693"></a>

#### Use saved payment methods

For eligible physical-goods purchases, optional UI can let customers select a
payment method they previously saved with your service. This flow can display
eligible saved methods but cannot collect new payment credentials. Your MCP
server processes the purchase and returns the authoritative order result.

<a name="section-1694"></a>

#### Use the ChatGPT payment sheet

Embedded checkout with the ChatGPT payment sheet is in private beta for select
marketplaces and is not available to all developers or users.

For enabled integrations, `window.openai.requestCheckout` opens the ChatGPT
payment sheet:

```tsx
const order = await window.openai.requestCheckout(checkoutSession);
```

The checkout flow has four parts:

1. An MCP tool returns a checkout session in `structuredContent`.
2. The component displays the line items, totals, terms, and fulfillment
   choices.
3. The component calls `requestCheckout(checkoutSession)` after the user
   chooses to pay.
4. ChatGPT sends the selected payment token to the MCP server's
   `complete_checkout` tool, which charges the payment method and returns the
   completed order.

The checkout session must include:

- A unique session ID.
- Line items and quantities.
- Totals in integer minor currency units.
- Payment-provider and merchant metadata.
- Required legal, privacy, refund, and support links.

Treat the server as the source of truth for prices and order status. Verify the
payment token, make the operation idempotent, persist the order, and return an
authoritative receipt. Never trust totals calculated only in the component.

Use `payment_mode: "test"` to exercise the end-to-end flow without moving real
funds. Handle cancellation, declined payments, and payment-provider errors in
the component.

For complete checkout-session fields, payment-provider behavior, the
`complete_checkout` result shape, and delegated-payment requirements, see the
[checkout API reference](https://developers.openai.com/plugins/build/monetization).

<a name="section-1695"></a>

### Annotations Extensibility

Source: [Annotations Extensibility](annotations-extensibility.md)

The Browser Annotation API lets your website customize what people select,
what context accompanies their feedback, and which controls they use to preview
changes before sending an annotation to ChatGPT.

In ChatGPT Enterprise and Edu workspaces, an admin must allow **Site
annotation customizations** through workspace policy.

[Browser annotations](browser.md) work on your site without any code changes.
People can select part of a page, add a comment, and send it in Context to Codex or ChatGPT.

As a developer, you can use the Browser Annotation API to provide context or controls specific to your application. For
example, you can attach previews for component variants in a design system preview for developers to know how to update the components on a website.

The examples use TypeScript. Save a copied example as `annotations.ts` and compile it for the browser:

```bash
npm install --save-dev esbuild
npx esbuild annotations.ts --format=esm --outfile=annotations.js
```

Load the compiled module after adding the example's HTML elements to your page:

```html snippet=setup reason="Load the compiled example module on a page with the documented HTML elements."
<script type="module" src="./annotations.js"></script>
```

If your application already builds TypeScript, include the example in that build instead.

To get help understanding the Browser Annotation API or adding annotation support to your website, install the Annotations Extensibility plugin.

Install the Annotations Extensibility plugin

Try it

See the Browser Annotation API in action on this guide.

1. Open this page in ChatGPT's built-in browser.
2. Try opening the suggested prompt that will appear in this card.
3. Enter [Annotation mode](browser.md), then select the table below or a code sample to switch between predefined layouts and themes.
4. You can still annotate any item on the page and see default annotation behavior.

Open in ChatGPT's browser

    Open suggested prompt

    Enter Annotation mode

<a name="section-1696"></a>

#### Choose what to customize

Start with the integration that fits your website:

| Goal                                                             | Integration                                                    |
| ---------------------------------------------------------------- | -------------------------------------------------------------- |
| Make a card or other group of elements selectable as one object  | [Selection targets](codex-manual--part-5.md#section-1697)              |
| Let people select a phrase or sentence                           | [Text selection containers](codex-manual--part-5.md#section-1698)            |
| Include additional context with a selection                      | [Selection metadata](codex-manual--part-5.md#section-1699)              |
| Open an annotation from your own button with a suggested comment | [Annotation requests](codex-manual--part-5.md#section-1700)   |
| Request feedback on an exact passage from your own UI            | [Text-range requests](codex-manual--part-5.md#section-1701) |
| Show advanced controls when an annotation opens                  | [Editor defaults](codex-manual--part-5.md#section-1702)            |
| Preview application properties or collect choices                | [Custom controls](codex-manual--part-5.md#section-1703)                        |
| Select individual objects drawn inside a canvas                  | [Annotation surfaces](codex-manual--part-5.md#section-1709)         |
| Turn Annotation mode on or off from your site                    | [Annotation mode controls](codex-manual--part-5.md#section-1714)           |

This guide targets the DevDay 2026 release of the ChatGPT desktop app and later.
The JavaScript API is available through `document.oai.annotation` in the app's
built-in browser, on secure, top-level pages such as HTTPS or localhost. When
enabled, the browser installs it before your page's scripts run. Feature-detect
each method to support older or unsupported browsers, then initialize your
integration once its DOM elements exist. No readiness event or polling is needed.

API methods return synchronously, and registration handles are ready to use
immediately. The browser can finish loading the annotation editor afterward.
A surface's `hitTest` callback can return a promise.

<a name="section-1697"></a>

#### Customize selection targets

By default, Annotation mode selects elements from the page's DOM, favoring
targets such as text, images, and controls. To make a larger object selectable,
mark its containing region with `oai-annotation-container` and its selectable
descendants with `oai-annotatable`.

This example makes a chart card selectable as one object:

```html
<section oai-annotation-container>
  <article id="chart-card" oai-annotatable="Q3 Revenue">
    <h2>Q3 Revenue</h2>
    <p>$120,000 this quarter</p>
    <button type="button">More info</button>
  </article>
</section>
```

Pointing anywhere within the card highlights the entire card. The optional
`oai-annotatable` value gives the object a name shown to the user and the model.
Choose names that distinguish nearby objects, or omit the value.

The container defines where these selection rules apply. An
`oai-annotatable` attribute on its own doesn't change selection behavior.
Within a container, the browser selects the nearest marked target containing
the element under the pointer. Nested containers use the nearest container.
Unmarked areas inside a container create a webpage annotation; areas outside
all containers keep the default behavior.

<a name="section-1698"></a>

#### Enable text selection

Add `oai-annotation-container-text` to a region to let people drag to select text
during Annotation mode. The attribute doesn't need a value:

```html
<article oai-annotation-container-text>
  <h2>Design guidelines</h2>
  <p>Use consistent spacing between related components.</p>
  <p>Leave more space between separate groups.</p>
</article>
```

Releasing a nonempty selection opens the text annotation editor with the
selected range and its context. Clicking without selecting text doesn't create
an annotation. **Escape** or a canceled gesture cancels the selection.

The nearest text or DOM selection container determines how a gesture begins.
Text containers don't use `oai-annotatable` markers for element picking. Nest
an `oai-annotation-container` to restore element picking, or a text container to
restore text selection. If both attributes are on one element, text selection
takes precedence.

Text selection follows the page's normal selection rules and can extend beyond
the starting container. A container doesn't clip the range or enable selection
inside an iframe. Text fields remain selectable, but ordinary page clicks and
native actions on controls remain blocked during Annotation mode. Explicit
`request()` calls keep their existing behavior.

Text selection containers take effect only during Annotation mode when the
site annotation capability and per-site setting are enabled.

<a name="section-1699"></a>

#### Add context to a selection

Add `oai-annotation-metadata` to a marked target to include context that may not
be visible on the page. For example, a fictional contact row can include an
email address for a request to draft an email:

```html
<section oai-annotation-container>
  <div
    id="contact-row"
    oai-annotatable="Alex Morgan"
    oai-annotation-metadata='{"email":"alex@example.com"}'
  >
    <div>Alex Morgan</div>
    <div>Project lead</div>
  </div>
</section>
```

Try it

        Alex Morgan
        Project lead

      Select the contact in Annotation mode to see the email address included as
      context.

Selecting either line selects the entire row. The metadata appears with the
annotation and accompanies it in the conversation. Include only context you
intend to share with both the user and the model. Sending an email would still
require a connected email tool.

Use a small, flat JSON object with these limits:

- Up to six properties, with string, finite number, boolean, or `null` values.
- Keys up to 64 characters and string values up to 256 characters.
- Up to 2,048 bytes for the serialized object.

Keys must start with an ASCII letter and contain only ASCII letters, digits,
spaces, underscores, or hyphens. Use single spaces between words. Nested
objects and arrays aren't supported. The browser ignores invalid metadata.

You can also provide metadata through `request()` or a surface's `hitTest`
result.

<a name="section-1700"></a>

#### Open an annotation from your website

Call `document.oai.annotation.request(target, options)` directly from a user
interaction, such as a button press. The target can be a connected HTML element
within the visible area of the current document or a
[DOM `Range`](codex-manual--part-5.md#section-1701). It doesn't need annotation
attributes. Virtual object IDs aren't supported.

Site-initiated requests may require user permission; users can re-enable blocked
annotation features under **Site tools > Annotation features**.

This example opens an annotation on a paragraph without selection attributes.
Run the script after both elements exist:

```html
<p id="delivery-summary">
  Standard delivery takes three to five business days.
</p>
<button id="discuss-delivery" type="button" hidden>Explain more</button>
```

```typescript
const summary = document.getElementById("delivery-summary") as HTMLElement;
const button = document.getElementById("discuss-delivery") as HTMLButtonElement;

button.hidden = typeof document.oai?.annotation?.request !== "function";

button.addEventListener("click", () => {
  const annotation = document.oai?.annotation;
  if (typeof annotation?.request !== "function") return;

  annotation.request(summary, {
    initialComment: "Explain this delivery estimate.",
  });
});
```

Selecting **Explain more** asks the browser to open an annotation with the
paragraph selected and an editable comment. The person can edit, save, and send it with
their message. Opening an annotation doesn't send a message to ChatGPT; only
the user can submit it.

Try it

      Standard delivery takes three to five business days.

      Explain more

Keep the call within the active user interaction. Awaiting a network request
first can lose that interaction.

The optional second argument supports these fields:

| Option                | Behavior                                                                                                                                                                                                                                                                               |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `mode`                | Use `"advanced"` to open advanced controls for an element, or `"default"` to use the default editor behavior. Defaults to `"default"`. Custom controls can still open with `"default"`; see [Editor defaults](codex-manual--part-5.md#section-1702). Text ranges support only `"default"`. |
| `enterAnnotationMode` | Set to `true` to enter Annotation mode and remain in it after canceling or sending the annotation.                                                                                                                                                                                     |
| `omitScreenshot`      | Set to `true` to omit the automatic screenshot for this annotation. Defaults to `false`, which preserves normal screenshot behavior. Applies to element and text-range requests.                                                                                                       |
| `metadata`            | Valid, nonempty metadata replaces the target's HTML metadata for this request. This option is ignored for text ranges and when the target element is inside a shadow DOM.                                                                                                              |
| `initialComment`      | Supplies an editable comment, up to 240 UTF-16 code units.                                                                                                                                                                                                                             |

`request()` returns an object with an `accepted` boolean. Check
`result.accepted`, not the result object, to see whether the browser received
and validated the request. It doesn't confirm that the editor opened or that
the person saved or sent an annotation.

While the editor loads, the browser can hold one accepted request. It can
decline another while a request is pending, an editor is open, or ChatGPT is
controlling the browser.

<a name="section-1701"></a>

#### Request an annotation for a text range

Pass a DOM `Range` to request feedback on a passage without changing the browser's
text selection. This example selects only the highlighted phrase; it doesn't need
an `oai-annotation-container-text` attribute:

```html
<p>
  Your trial includes full access for <mark id="draft-passage">14 days</mark>.
</p>
<button id="discuss-passage" type="button" hidden>
  Ask about highlighted text
</button>
```

Run this script after both elements exist:

```typescript
const passage = document.getElementById("draft-passage") as HTMLElement;
const button = document.getElementById("discuss-passage") as HTMLButtonElement;

button.hidden = typeof document.oai?.annotation?.request !== "function";

button.addEventListener("click", () => {
  const annotation = document.oai?.annotation;
  if (typeof annotation?.request !== "function") return;

  const range = document.createRange();
  range.selectNodeContents(passage);
  annotation.request(range, {
    initialComment: "Explain when this trial ends.",
  });
});
```

Try it

      Your trial includes full access for
      14 days.

      Open an annotation on just the highlighted words.

      Ask about highlighted text

The range must contain nonempty visible text in the current document, with at
least part of the selection in the visible page area. It can contain at most
20,000 UTF-16 code units. Collapsed ranges, whitespace-only text, hidden selected
text, and ranges in closed shadow roots aren't supported.

Text-range requests use only the default text editor. A request with
`mode: "advanced"` is rejected, and request metadata is ignored. Keep the target
text available while an accepted request waits for the editor: the browser
checks the range again before opening it. Text selection containers separately
enable people to drag to select text during Annotation mode.

<a name="section-1702"></a>

#### Choose the editor's default mode

To show advanced controls immediately for annotations opened through the
browser's selection UI, add this tag to your page's ``:

```html
<meta name="oai-annotation-editor-default-mode" content="advanced" />
```

For annotations opened from your own UI, pass `{ mode: "advanced" }` to
`request()`. Use `mode: "default"`, or omit it, for the default editor behavior.
The page's meta setting doesn't override this request option. Default mode
doesn't guarantee a comment-only editor: custom controls with proposed starting
values, or controls that omit `currentValue`, can open the controls editor.

Manual **Adjust**, collapse, and **Option-click** controls are available only in
Codex or on localhost. On hosted sites in ChatGPT, registered custom controls
appear automatically without an **Adjust** or collapse button. Page-requested
advanced mode still works there.

<a name="section-1703"></a>

#### Add custom controls

Use `registerControls()` to associate annotation controls with one or more DOM
elements. Controls can preview application properties, such as a spacing token,
or collect choices to include with a request, such as an email tone.

<a name="section-1704"></a>

#### Preview a shared spacing token

Both cards in this example use the same CSS property. Register the controls on
the cards directly; selection attributes aren't required:

```html
<style>
  #component-preview {
    --card-padding: 16px;
  }

  .preview-card {
    padding: var(--card-padding);
    border: 1px solid #d1d5db;
  }
</style>

<section id="component-preview">
  <article class="preview-card">Profile card</article>
  <article class="preview-card">Summary card</article>
</section>
```

Run this script after creating the preview:

```typescript
const preview = document.getElementById("component-preview") as HTMLElement;
const annotation = document.oai?.annotation;

function previewSpacing(event: Event) {
  const { callback, value } = (
    event as CustomEvent<{ callback: string; value: number | string }>
  ).detail;
  if (callback === "setCardPadding") {
    preview.style.setProperty("--card-padding", `${value}px`);
  }
}

let registration: { dispose(): void } | undefined;
if (typeof annotation?.registerControls === "function") {
  preview.addEventListener("oaiannotationcontrolchange", previewSpacing);
  registration = annotation.registerControls({
    targets: preview.querySelectorAll(".preview-card"),
    controlsHeading: "Card spacing",
    controlsMode: "replace",
    controls: [
      {
        type: "range",
        label: "Card padding (pixels)",
        callback: "setCardPadding",
        reference: "--card-padding",
        min: 8,
        max: 32,
        step: 4,
        currentValue: 16,
      },
    ],
  });
}

function disposeAnnotationControls() {
  preview.style.removeProperty("--card-padding");
  registration?.dispose();
  preview.removeEventListener("oaiannotationcontrolchange", previewSpacing);
}
```

Try it

    Card padding (pixels)

        Profile card

        Summary card

      Select either card in Annotation mode, then change Card padding (pixels).
      Select Adjust if needed. Both cards update together.

Annotate either card and change **Card padding (pixels)** from 16 to 24. On
hosted sites in ChatGPT, the controls appear automatically; in Codex or on
localhost, select **Adjust** if needed. Both cards update. The annotation records the label, reference,
and old and new values. Clearing the preview restores the original padding.
Call `disposeAnnotationControls()` when removing the component.

<a name="section-1705"></a>

#### Collect a choice without a preview

This example offers an email tone for a plain paragraph. It doesn't need
selection attributes or metadata. Run the script after the paragraph exists:

```html
<p id="email-draft">Draft a follow-up email about the project timeline.</p>
```

```typescript
const draft = document.getElementById("email-draft") as HTMLElement;
const registration = document.oai?.annotation?.registerControls?.({
  targets: draft,
  controlsHeading: "Email options",
  controlsMode: "replace",
  controls: [
    {
      type: "select",
      label: "Email tone",
      callback: "emailTone",
      options: [
        { label: "Professional", value: "professional" },
        { label: "Friendly", value: "friendly" },
        { label: "Direct", value: "direct" },
      ],
      defaultValue: "professional",
    },
  ],
});
```

This control doesn't need an event handler because it doesn't preview a page
change. Omitting `currentValue` tells the browser to include the selected tone
even if the user keeps the initial option. Call `registration?.dispose()` when
removing the paragraph.

For select controls, preview callbacks receive `option.value`, such as
`"professional"`. Annotation history and ChatGPT receive the visible
`option.label`, such as `"Professional"`, for both the previous and selected
options. Use labels that explain each choice; internal IDs in `value` aren't
sent as the choice's text.

<a name="section-1706"></a>

#### Configure controls and starting values

Use `controlsMode: "replace"` to show only your controls for the registered
targets, or `"extend"` to show them alongside built-in controls. An optional
`controlsHeading` names the panel. The browser trims it and accepts one to 80
characters. Without a heading, the panel shows the element's HTML tag. The
heading isn't included in the context sent to ChatGPT.

A registration supports up to 12 controls. Each requires a `type`, visible
`label`, and `callback` identifier.

**Name controls by what they change.** Use a stable property or design-role
label, such as "Page background," "Primary brand color," or "Accent color,"
rather than the current value, such as "Warm ivory" or "Deep forest." The label
should remain meaningful when the value changes. Use `currentValue` for the
existing value and `reference` for the underlying token or property.

For example, this control definition keeps the label separate from the color:

```javascript
const pageBackgroundControl = {
  type: "color",
  label: "Page background",
  callback: "setPageBackground",
  reference: "--color-background",
  currentValue: "#f6f3ec",
};
```

Try it

    Page background

      Page preview

      Select the preview in Annotation mode, then change Page background. Select
      Adjust if needed. The label stays the same as the color changes.

The supported control types are:

| Type     | Value                          | Additional fields                                 |
| -------- | ------------------------------ | ------------------------------------------------- |
| `color`  | Hex color, such as `"#2563eb"` | None                                              |
| `range`  | Number                         | `min`, `max`, and `step`                          |
| `select` | String                         | `options`, an array of `{ label, value }` objects |
| `toggle` | boolean                        | None                                              |

`callback` is a string identifier, not a JavaScript function. Make it unique
within the registration, start it with an ASCII letter, and use ASCII letters,
digits, underscores, or hyphens. An optional `reference` identifies the property
being changed and accompanies the label and value in the annotation.

Set `currentValue` to the property's valid ordinary value, including unsaved
edits. Don't use preview state or unfinished input as the baseline. The browser
uses it for before-and-after changes and resets. When application state changes, use
`registration.update({ controls })` to refresh the controls' `currentValue`
values. Updates affect future annotations; existing annotations retain their
captured values.

Set `defaultValue` for a suggested starting value; it takes precedence over
`currentValue` for the initial control
state. If you omit both, the control starts with white for a color, the minimum
for a range, the first option for a select, or `false` for a toggle.

Keep proposed values separate from ordinary drafts. If an update throws or a
request fails or returns `accepted: false`, discard the attempted proposal and
restore the prior controls and proposal state. Retain proposals when a request
is accepted: the browser may queue it before capturing the controls.

<a name="section-1707"></a>

#### Validate controls and registrations

The browser validates registrations and updates against these limits:

| Field or resource   | Constraint                                                                                                                                                                                                                                                                        |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Controls            | Up to 12 per registration, with unique `callback` identifiers. Use only the fields defined for the control type.                                                                                                                                                                  |
| Labels and headings | Control labels, option labels, and `controlsHeading` must be nonempty after trimming and at most 80 UTF-16 code units. Control text can't contain control characters or direction-changing characters.                                                                            |
| Identifiers         | `callback` is at most 80 UTF-16 code units after trimming, using the format described above. `reference` is 1–80 characters and allows ASCII letters, digits, and `_ . / : @ $ # -`, without spaces.                                                                              |
| Select options      | 1–12 options with distinct `value` strings of at most 512 UTF-16 code units. Supplied `currentValue` and `defaultValue` must match an option's value.                                                                                                                             |
| Range values        | `min`, `max`, `currentValue`, and `defaultValue` must be finite numbers between −10,000 and 10,000. Require `min < max`, a `step` from 0.001 to 10,000 that is no larger than `max - min`, and starting values within the range. Starting values don't have to align with `step`. |
| Colors and toggles  | Colors must use 3, 4, 6, or 8 hexadecimal digits after `#`. Toggle values must be `true` or `false`.                                                                                                                                                                              |
| Targets             | 1–128 target entries when registering, all elements in the current document. Updates can pass `targets: []` to detach. Each document supports up to 64 controls registrations and 1,024 registration-to-target associations.                                                      |
| Serialized controls | The JSON payload containing `controls`, `controlsHeading`, and `controlsMode` must fit within 16,384 UTF-16 code units. Use data that can be encoded as JSON, without functions, symbols, or big integers.                                                                        |

`registerControls()` and `registration.update()` can throw synchronously for
invalid definitions, targets, or exceeded limits. An update after `dispose()`
also throws. A rejected update preserves the previous registration, including
its controls and targets. Handle failures at the call site, keep ordinary
editing usable, and reuse or dispose of owned registrations to stay within the
limits.

<a name="section-1708"></a>

#### Handle previews and resets

The `oaiannotationcontrolchange` event bubbles from the selected element. Its
`detail` contains `callback`, `value`, and `action`:

| Action             | Apply the supplied value to                             |
| ------------------ | ------------------------------------------------------- |
| `preview`          | Show the requested change.                              |
| `preview-original` | Temporarily show the original state for comparison.     |
| `reset`            | Restore the original state when the preview is cleared. |

Apply the supplied value for every action, as the spacing example does. Make
handlers reversible and safe to call repeatedly. Preview events don't request
a permanent change; save through your application's normal save flow. Keep
ordinary drafts, unfinished input, and previews separate so unrelated edits
don't overwrite a preview. When someone edits the same setting, replace its
preview and update the baseline for future annotations.

Keep the registration handle for updates and cleanup. `update()` accepts any
combination of `targets`, `controls`, `controlsHeading`, and `controlsMode`.
Omitted fields keep their previous values. For example, use
`registration.update({ targets: newElement })` when replacing a component's DOM
element. Target collections capture existing elements and don't track future
selector matches.

Pass `targets: []` to detach the registration or `controls: []` to clear its
controls. Call `dispose()` and remove event listeners when removing the
integration. Cleanup must also restore ordinary rendering: `dispose()` only
removes the controls registration and doesn't undo your preview changes. The spacing example
removes its inline override to restore the original CSS value. Both methods
return synchronously without a value. Updates affect
future selections; saved annotations retain their captured controls and target.

Control events target the element captured by the annotation. Updating a
registration's targets does not redirect existing annotations. Reset events can
still fire on a removed element, so a listener on its former parent will not
receive them.

<a name="section-1709"></a>

#### Make canvas objects selectable

An annotation surface lets your application identify individual objects drawn
inside a canvas. Register the host element with `registerSurface()` and provide
a `hitTest` function that returns an object with a stable `id`, or `null` for
empty space.

The host must be a connected HTML element outside shadow DOM in a secure,
top-level document. Surface registration isn't supported inside an iframe.

<a name="section-1710"></a>

#### Start with picking and identity

This example draws a revenue bar and makes it selectable using only `hitTest`
and a stable object ID. Put the script after the canvas:

```html
<canvas id="revenue-canvas" width="480" height="240">
  Revenue this quarter: $120,000.
</canvas>
```

```typescript
const canvas = document.getElementById("revenue-canvas") as HTMLCanvasElement;
const context = canvas.getContext("2d") as CanvasRenderingContext2D;
const bar = { x: 40, y: 60, width: 320, height: 100 };

context.fillStyle = "#2563eb";
context.fillRect(bar.x, bar.y, bar.width, bar.height);

const surface = document.oai?.annotation?.registerSurface?.({
  element: canvas,
  hitTest({ clientX, clientY }) {
    const bounds = canvas.getBoundingClientRect();
    const scaleX = bounds.width / canvas.width;
    const scaleY = bounds.height / canvas.height;
    const rect = {
      x: bounds.left + bar.x * scaleX,
      y: bounds.top + bar.y * scaleY,
      width: bar.width * scaleX,
      height: bar.height * scaleY,
    };

    if (
      clientX < rect.x ||
      clientX > rect.x + rect.width ||
      clientY < rect.y ||
      clientY > rect.y + rect.height
    ) {
      return null;
    }

    return { id: "revenue-this-quarter" };
  },
});
```

Try it

        Circle
        Triangle
        Square
        Star

      Enter Annotation mode, then select a shape to see its name, ID, and fill
      color in the annotation. The space between shapes is not selectable.

In the code sample, selecting the bar in Annotation mode identifies it as
`revenue-this-quarter`.
Keep IDs stable within a surface. The example returns `null` for empty space.

`hitTest` can return a promise and receives an `AbortSignal` as `signal` to
cancel superseded work. The browser allows 250 milliseconds before falling
back to DOM selection. Errors and invalid results also fall back. Return
`null` explicitly for a successful hit test with no object.

Canceled work must still resolve or reject its promise. The browser permits
only one `hitTest` callback in flight and holds that slot until the promise
settles, even after cancellation or a timeout. If a worker handles picking,
settle the pending promise when its work is aborted; dropping a canceled worker
response can block subsequent canvas picking.

Call `surface?.invalidate()` after moving objects or changing zoom, and
`surface?.dispose()` when removing the integration. Both return synchronously
without a value.

<a name="section-1711"></a>

#### Add optional object context

The `id` is enough to identify the object. To include a display name, semantic
role, hidden context, or selection bounds, replace the successful return in
the preceding `hitTest` callback with:

```javascript
return {
  id: "revenue-this-quarter",
  name: "Revenue this quarter",
  role: "chart-bar",
  metadata: { metricId: "quarterly-revenue" },
  rect,
};
```

The optional `name` is visible to the user; `role` gives a short semantic
description. Include metadata only when it adds context that isn't already
visible. The optional `rect` uses CSS pixels relative to the visible page area,
matching `clientX` and `clientY`. The picking example already computes this
rectangle. Convert from scene coordinates, including scale, pan, and zoom.

<a name="section-1712"></a>

#### Add optional selection feedback

Use the optional `renderSelection` callback to draw your own hover and
selection feedback. It doesn't require the optional context fields.

For the canvas above, define this function and add
`renderSelection: renderRevenueSelection` to the `registerSurface()` options:

```typescript
function renderRevenueSelection({
  hoveredId,
  selectedId,
}: {
  hoveredId: string | null;
  selectedId: string | null;
}) {
  context.clearRect(0, 0, canvas.width, canvas.height);
  context.fillStyle = "#2563eb";
  context.fillRect(bar.x, bar.y, bar.width, bar.height);

  if (
    hoveredId === "revenue-this-quarter" ||
    selectedId === "revenue-this-quarter"
  ) {
    context.strokeStyle = "#111827";
    context.lineWidth = 3;
    context.strokeRect(bar.x, bar.y, bar.width, bar.height);
  }
}
```

This callback redraws the bar with an outline while it's hovered or selected.
When both IDs are `null`, it redraws the bar without an outline.

<a name="section-1713"></a>

#### Add controls to canvas objects

Register custom controls on the surface's DOM element. Drawn objects, called
virtual objects in the API, use your custom controls; built-in CSS and text
controls don't apply to them.

For multiple objects, use `renderSelection` to update the host's controls when
`selectedId` changes, before the browser captures the annotation. Control
events include `detail.virtualTarget: { surfaceId, targetId }`. Route each event
using that captured identity and its `callback`, rather than the current
selection. `targetId` matches the `id` from `hitTest`; `surfaceId` identifies the
browser's surface registration. Ordinary DOM events omit `virtualTarget`.

Preview, comparison, and reset events retain the original object's identity
after another object is selected. Reopening a saved annotation doesn't rerun
hit testing to replace its captured object or metadata.

<a name="section-1714"></a>

#### Control Annotation mode

Use `toggle()` to request a mode change, `isActive()` to read confirmed state,
and the document's `oaiannotationmodechange` event to keep your UI in sync.
Feature-detect both methods for older or unsupported browsers. Add this button,
then run the script after it exists:

```html
<button id="toggle-annotations" type="button" hidden>
  Enter annotation mode
</button>
```

```typescript
const button = document.getElementById(
  "toggle-annotations"
) as HTMLButtonElement;
const annotation = document.oai?.annotation;

function renderMode(active: boolean) {
  button.textContent = active
    ? "Exit annotation mode"
    : "Enter annotation mode";
}

const onModeChange = (event: Event) =>
  renderMode((event as CustomEvent<{ active: boolean }>).detail.active);
const onClick = () => annotation?.toggle(!annotation.isActive());

if (
  typeof annotation?.toggle === "function" &&
  typeof annotation?.isActive === "function"
) {
  document.addEventListener("oaiannotationmodechange", onModeChange);
  button.addEventListener("click", onClick);
  renderMode(annotation.isActive());
  button.hidden = false;
}

function cleanupAnnotationButton() {
  document.removeEventListener("oaiannotationmodechange", onModeChange);
  button.removeEventListener("click", onClick);
  button.hidden = true;
}
```

`toggle()` inverts the mode. Pass `true` to ensure it's on or `false` to ensure
it's off. Repeated requests with the same boolean are idempotent. Passing
`true` preserves an active editor or pending activation; `false` cancels
pending activation and uses the normal exit flow.

Call `toggle()` from a live user interaction. Its synchronous `{ accepted }`
result acknowledges the request, not a confirmed mode change. Browser
eligibility checks can still prevent the change. Read state from `isActive()`
and the event, as the example does.

`isActive()` needs no user gesture. The browser updates it before dispatching
`oaiannotationmodechange`, whose `event.detail.active` is a boolean. The browser
doesn't send an initial event or a duplicate for a forced no-op, so initialize your UI
from the getter. If access is revoked while active, a final event reports
`active: false` and a retained getter returns `false`.

Annotation mode captures page clicks. Hold **Space** to use page controls,
including your exit button, or exit through the browser's annotation UI.
Holding **Space** alone leaves `isActive()` true. The API doesn't support an
`oai-annotation-ignore` or other attribute that lets clicks pass through.

Exiting closes the editor and preserves saved annotations without submitting
them or moving them into the composer. Call `cleanupAnnotationButton()` when
removing the component. The captured API reference lets cleanup remove
listeners even if the namespace has disappeared.

<a name="section-1715"></a>

#### Test your integration

Open your website in the desktop app's built-in browser and test the features
you added:

1. Enter Annotation mode and select objects and text. Check that highlights,
   names, ranges, and metadata match the intended targets.
2. Open an annotation from your site's button. Check the selected element or
   text range, initial comment, and editor mode.
3. Change a custom control, compare with the original, and clear the preview.
   Check that your application restores the original state.
4. For canvas content, test empty space, resizing, and scene changes. Switch
   objects and confirm control events still update the captured target. Cancel
   an asynchronous hit test and confirm that later picks still work.
5. Save, reopen, and edit an annotation from the composer's attachment preview.
   Check that it retains its controls and target, and that removing it clears
   any preview.
6. Send an annotation with a message. Confirm that ChatGPT receives the
   selected content, metadata, and requested values, including visible select
   labels and unchanged choices on controls that omit `currentValue`.
7. Open the site in a browser without the API and verify that normal
   interactions still work.

To expose actions ChatGPT can take on your website, add
[Site tools (WebMCP)](webmcp.md). Annotations bring the person's selection
and feedback into the conversation; site tools let the agent act on that
context through your application's existing capabilities.

<a name="section-1716"></a>

### Authentication

Source: [Authentication](https://developers.openai.com/plugins/build/auth.md)

<a name="section-1717"></a>

#### Authenticate your users

Many plugin MCP servers can operate in a read-only, anonymous mode, but
anything that exposes customer-specific data or write actions should
authenticate users.

Published plugins can run in ChatGPT and Codex. The MCP authorization contract
applies across both products; this guide calls out ChatGPT-specific client
details when a callback, metadata document, or linking interface differs by
surface.

You can integrate with your own authorization server when you need to connect
to an existing server-side application or share data between users.

<a name="section-1718"></a>

#### Custom auth with OAuth 2.1

For an authenticated MCP server, you are expected to implement an OAuth 2.1 flow that conforms to the [MCP authorization spec](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization).

<a name="section-1719"></a>

#### Components

- **Resource server:** Your MCP server, which exposes tools and verifies access tokens on each request.
- **Authorization server:** Your identity provider or custom implementation that issues tokens and publishes discovery metadata.
- **Client:** The OpenAI host, such as ChatGPT or Codex, acting on behalf of the
  user. Supported clients use Client ID Metadata Documents (CIMD), dynamic
  client registration (DCR), predefined OAuth clients, and PKCE.

<a name="section-1720"></a>

#### MCP authorization spec requirements

- Host protected resource metadata on your MCP server
- Publish OAuth metadata from your authorization server
- Echo the `resource` parameter throughout the OAuth flow
- Choose how the OpenAI host identifies or registers its OAuth client: CIMD,
  DCR, or a predefined OAuth client
- Publish the token endpoint authentication methods your authorization server accepts

Here is what the spec expects, in plain language.

<a name="section-1721"></a>

#### Host protected resource metadata on your MCP server

- You need an HTTPS endpoint such as `GET https://your-mcp.example.com/.well-known/oauth-protected-resource` (or advertise the same URL in a `WWW-Authenticate` header on `401 Unauthorized` responses) so ChatGPT knows where to fetch your metadata.
- That endpoint returns a JSON document describing the resource server and its available authorization servers:

```json
{
  "resource": "https://your-mcp.example.com",
  "authorization_servers": ["https://auth.yourcompany.com"],
  "scopes_supported": ["files:read", "files:write"],
  "resource_documentation": "https://yourcompany.com/docs/mcp"
}
```

- Key fields you must populate:
  - `resource`: the canonical HTTPS identifier for your MCP server. ChatGPT sends this exact value as the `resource` query parameter during OAuth.
  - `authorization_servers`: one or more issuer base URLs that point to your identity provider. ChatGPT will try each to find OAuth metadata.
  - `scopes_supported`: optional list that helps ChatGPT explain the permissions it is going to ask the user for.
  - Optional extras from [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) such as `resource_documentation`, `resource_policy_uri`, or `resource_tos_uri` make it easier for clients and admins to understand your setup.

When you block a request because it is unauthenticated, return a challenge like:

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer resource_metadata="https://your-mcp.example.com/.well-known/oauth-protected-resource",
                         scope="files:read"
```

That single header lets ChatGPT discover the metadata URL even if it has not seen it before.

<a name="section-1722"></a>

#### Publish OAuth metadata from your authorization server

If you submit a new public plugin with a fixed MCP URL, also list your
[OAuth endpoints and client mode](https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission)
in the ZIP. Publishing discovery metadata doesn't replace this step.

- Your identity provider must expose one of the well-known discovery documents so ChatGPT can read its configuration:
  - OAuth 2.0 metadata at `https://auth.yourcompany.com/.well-known/oauth-authorization-server`
  - OpenID Connect metadata at `https://auth.yourcompany.com/.well-known/openid-configuration`
- Each document answers three big questions for the OpenAI host: where to send
  the user, how to exchange codes, and how to identify itself. A typical
  response looks like:

```json
{
  "issuer": "https://auth.yourcompany.com",
  "authorization_response_iss_parameter_supported": true,
  "authorization_endpoint": "https://auth.yourcompany.com/oauth2/v1/authorize",
  "token_endpoint": "https://auth.yourcompany.com/oauth2/v1/token",
  "client_id_metadata_document_supported": true,
  "token_endpoint_auth_methods_supported": ["none", "private_key_jwt"],
  "registration_endpoint": "https://auth.yourcompany.com/oauth2/v1/register",
  "code_challenge_methods_supported": ["S256"],
  "scopes_supported": ["files:read", "files:write"]
}
```

- Fields that must be correct:
  - `issuer`: the canonical authorization server identifier. Use this exact
    value in the protected resource metadata `authorization_servers` list.
  - `authorization_response_iss_parameter_supported`: set this to `true`
    only when your authorization server returns an `iss` parameter in every
    authorization response, including error responses.
  - `authorization_endpoint`, `token_endpoint`: the URLs ChatGPT needs to run the OAuth authorization-code + PKCE flow end to end.
  - `client_id_metadata_document_supported`: set to `true` when you want ChatGPT to use CIMD for client registration. ChatGPT prioritizes CIMD when it is available, but the plugin builder can choose DCR when both CIMD and DCR are available.
  - `token_endpoint_auth_methods_supported`: include the token endpoint authentication methods your authorization server accepts. This applies to CIMD, DCR, and predefined OAuth clients. For CIMD, ChatGPT supports `none` for public-client token exchange and `private_key_jwt` for signed client assertion token exchange. Other OAuth clients commonly use `none`, `client_secret_post`, or `client_secret_basic`.
  - `registration_endpoint`: include this when you support dynamic client registration (DCR), which lets ChatGPT create and reuse a dedicated `client_id` for the MCP server connection.
  - `code_challenge_methods_supported`: must include `S256`. MCP servers are
    unsupported when their authorization server metadata omits this field or
    does not advertise `S256`, as required by the
    [MCP authorization specification](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#authorization-code-protection).
  - Optional fields follow [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) / [OpenID Discovery](https://openid.net/specs/openid-connect-discovery-1_0.html); include whatever helps your administrators configure policies.

<a name="section-1723"></a>

#### OIDC scopes

- If your provider advertises OIDC scopes (for example, `openid`, `email`, `profile`) in `scopes_supported` of its `.well-known/oauth-authorization-server` or `.well-known/openid-configuration` document, ChatGPT requests those scopes by default during the OAuth flow.
- Some identity providers may not enable advertised OIDC scopes by default. Check your provider's configuration settings and make sure every advertised scope is enabled for the OAuth client, whether it uses CIMD, was created manually, or was created through DCR.

<a name="section-1724"></a>

#### Support workspace domain restrictions

ChatGPT Enterprise workspaces can verify ownership of email domains. When an
OAuth-linked plugin provides the user's verified email address, ChatGPT can use
the email domain to prevent that corporate identity from linking the plugin in
a personal workspace or another workspace outside the organization.

To support this protection, configure your authorization server to:

- Publish OpenID Connect discovery metadata.
- Advertise and enable the `openid` and `email` scopes.
- Advertise a UserInfo Endpoint that returns the user's `email` claim and
  `email_verified: true`.

You can also return these claims in an ID token during the OAuth flow, but the
UserInfo Endpoint is required for workspace domain restrictions.

The Enterprise workspace must also verify its domain. Your authorization server
provides the user identity that ChatGPT compares with verified domains
configured for the workspace; it does not verify workspace ownership of a
domain.

<a name="section-1725"></a>

#### Preserve login context during reauthorization

When ChatGPT reauthorizes an existing link, including to request additional OAuth scopes, it may include the prior OIDC ID token in the authorization request as the standard `id_token_hint` parameter. To let users grant additional scopes without starting login from scratch, configure your authorization server to issue an ID token during the original OAuth flow and honor `id_token_hint` during authorization.

This optimization is optional. Reauthorization still works when an ID token is unavailable or your authorization server does not use the hint.

<a name="section-1726"></a>

#### Protect callbacks with issuer identification

OpenAI hosts use [RFC 9207 issuer
identification](https://www.rfc-editor.org/rfc/rfc9207#section-2.4) to protect
OAuth callbacks against authorization server mix-up attacks. To let ChatGPT
and Codex use a stable redirect URI when creating an eligible OAuth client:

- Set `authorization_response_iss_parameter_supported: true` in your
  [authorization server
  metadata](https://www.rfc-editor.org/rfc/rfc9207#section-3).
- Use the same issuer identifier in the metadata `issuer` field and
  the protected resource metadata `authorization_servers` list.
- Return `iss` in every successful and error authorization response. Its value
  must exactly match the metadata `issuer`; clients use exact string
  comparison and do not normalize trailing slashes, paths, ports, or casing.

ChatGPT and Codex record the selected metadata `issuer` before redirecting
the user and check the returned `iss` before exchanging the authorization
code. If the server advertises issuer identification but omits `iss` or
returns a mismatch, ChatGPT and Codex reject the response. These requirements
follow the [MCP authorization response validation
rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation).

<a name="section-1727"></a>

#### Redirect URL

Copy the exact production redirect URI shown in the MCP server's management page into
your authorization server's allowlist.

- If your authorization server does not meet the issuer identification
  requirements above, ChatGPT uses the callback-ID-specific redirect URI
  `https://chatgpt.com/connector/oauth/{callback_id}`.
- If your authorization server meets those requirements, ChatGPT uses the
  stable redirect URI
  `https://chatgpt.com/connector_platform_oauth_redirect`.

MCP servers published before ChatGPT introduced callback-ID-specific redirects also
continue to use the stable redirect URI.

<a name="section-1728"></a>

#### Echo the `resource` parameter throughout the OAuth flow

- Expect ChatGPT to append `resource=https%3A%2F%2Fyour-mcp.example.com` to both the authorization and token requests. This ties the token back to the protected resource metadata shown above.
- Configure your authorization server to copy that value into the access token (commonly the `aud` claim) so your MCP server can verify the token was minted for it and nobody else.
- If a token arrives without the expected audience or scopes, reject it and rely on the `WWW-Authenticate` challenge to prompt ChatGPT to re-authorize with the correct parameters.

<a name="section-1729"></a>

#### Support the authorization-code flow

- ChatGPT, acting as the MCP client, performs the authorization-code flow with PKCE using the `S256` code challenge so intercepted authorization codes cannot be replayed by an attacker.
- Your authorization server must publish `code_challenge_methods_supported` with `S256` so clients can confirm PKCE support from metadata.

<a name="section-1730"></a>

#### OAuth flow

Provided that you have implemented the MCP authorization spec delineated above, the OAuth flow will be as follows:

1. ChatGPT queries your MCP server for protected resource metadata.

2. ChatGPT identifies itself as the OAuth client. When the MCP server uses CIMD, ChatGPT skips dynamic client registration and sends a CIMD document URL as the `client_id`. For authorization servers that meet the issuer identification requirements above, ChatGPT uses the stable `https://chatgpt.com/oauth/client.json`; for other servers, it uses the callback-ID-specific `https://chatgpt.com/oauth/{callback_id}/client.json`. The MCP server's management page shows the exact client metadata document and redirect URI for the connection's callback mode. When the MCP server uses DCR, ChatGPT calls your authorization server's `registration_endpoint` once for the MCP server connection, receives a generated `client_id`, and reuses that client for the connection.

When using CIMD, there is no client registration step. The following screen shows the DCR path:

3. When the user first invokes a tool, the ChatGPT client launches the OAuth authorization code + PKCE flow. The user authenticates and consents to the requested scopes.

4. ChatGPT exchanges the authorization code for an access token and attaches it to subsequent MCP requests (`Authorization: Bearer `).

5. Your server verifies the token on each request (issuer, audience, expiration, scopes) before executing the tool.

<a name="section-1731"></a>

#### Client registration

Use [Client ID Metadata Documents (CIMD)](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#client-id-metadata-documents) as the preferred client registration method when your authorization server supports it and the plugin builder chooses it. With CIMD, ChatGPT uses an HTTPS metadata document URL as its `client_id`. Your authorization server fetches that document, validates the published client metadata and redirect resource identifiers, and treats the URL as ChatGPT's stable client identity.

If you support CIMD, set `client_id_metadata_document_supported: true` in your authorization server metadata. This lets ChatGPT use one stable client identity for MCP servers that choose CIMD, which your authorization server can use for redirect URI allowlists, rate limits, and other policies.

ChatGPT is adopting the CIMD transition proposed in
[MCP SEP-3149](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3149).
Its production CIMD document publishes
`token_endpoint_auth_methods_supported` as an array of methods that ChatGPT
can use, with no preference order. During the transition, it also publishes
the legacy singular `token_endpoint_auth_method` as a preference:

```json
{
  "token_endpoint_auth_methods_supported": ["none", "private_key_jwt"],
  "token_endpoint_auth_method": "private_key_jwt"
}
```

The plural field has different perspectives in the two documents:
authorization server metadata lists the methods your token endpoint accepts,
while ChatGPT's CIMD document lists the methods ChatGPT can use. ChatGPT
selects a method from the intersection of those sets. When the singular legacy
preference is in the intersection, ChatGPT uses it for compatibility with
authorization servers that still treat the singular field as binding.
Otherwise, ChatGPT can use another method in the intersection.

Authorization servers that read the plural CIMD field should accept any method
in the intersection unless local security policy disallows that method for the
client. They must reject methods outside the intersection. The `client_id` URL
stays stable and does not use query parameters to select a method-specific
document.

The supported methods are:

- `none`: use this public-client flow when your token endpoint supports PKCE-based authorization-code exchange without client authentication. ChatGPT does not store a per-client secret.
- `private_key_jwt`: use this signed client assertion flow when your token endpoint requires client authentication. ChatGPT publishes a public JWKS URL in its CIMD metadata. The JWKS is served from `/oauth/jwks.json` on the metadata origin. ChatGPT signs token requests server-side with a managed private key and `kid`; your authorization server verifies the assertion against the public JWKS.

DCR is still supported. If you include `registration_endpoint`, ChatGPT can register dynamically when the plugin builder chooses DCR or CIMD is not available. ChatGPT runs DCR once per MCP server connection, then keeps and reuses the registered OAuth client for that connection. DCR can still create many registered clients across many separate connections, so CIMD is usually easier to administer at scale.

Keep the registered OAuth client and any client secret valid while the MCP server connection is in use. If your authorization server expires, deletes, or replaces either credential, users and reviewers may receive an `invalid_client` error when they connect. Access and refresh tokens can still expire or rotate normally.

<a name="section-1732"></a>

#### Client identification

A frequent question is how your MCP server can confirm that a request actually comes from ChatGPT. ChatGPT presents an OpenAI-managed client certificate when connecting to MCP servers, so you can verify the client at the transport layer with mTLS. You can also allowlist ChatGPT’s [published egress IP ranges](https://developers.openai.com/api/docs/guides/ip-addresses). ChatGPT does **not** support machine-to-machine OAuth grants such as client credentials, service accounts, or JWT bearer assertions, nor can it present custom API keys or customer-provided mTLS certificates.

CIMD further strengthens client identification by giving your authorization server a stable, HTTPS-hosted declaration of ChatGPT’s identity. When you use `private_key_jwt`, verify ChatGPT's token endpoint client assertion against the public JWKS published in the CIMD metadata.

<a name="section-1733"></a>

#### Mutual TLS (mTLS)

ChatGPT now presents an OpenAI-managed client certificate when establishing TLS connections to MCP servers. If your application validates client certificates, configure it to trust the OpenAI certificate chain below.

- [Download OpenAI Root CA](https://developers.openai.com/plugins/mtls/openai-root-ca.pem)
- [Download OpenAI Connectors mTLS intermediate CA](https://developers.openai.com/plugins/mtls/openai-connectors-mtls-ca.pem)

To validate the client certificate when establishing the TLS connection to your MCP server:

- Verify a leaf certificate is present and chains to the OpenAI Connectors mTLS intermediate CA.
- Verify the leaf certificate is valid for client authentication.
- Verify the leaf certificate’s SAN `dnsName` is `mtls.prod.connectors.openai.com`.
- Avoid pinning a leaf certificate fingerprint; OpenAI may rotate the leaf certificate while keeping it under the published CA chain.

Use mTLS to authenticate ChatGPT as the MCP client. Continue to use OAuth 2.1 to authenticate the end user and authorize tool access.

<a name="section-1734"></a>

#### Choosing an identity provider

Most OAuth 2.1 identity providers can satisfy the MCP authorization requirements once they expose a discovery document, support CIMD with `none` or `private_key_jwt`, support DCR when needed, and echo the `resource` parameter into issued tokens. Prefer providers that support CIMD for client registration.

We _strongly_ recommend that you use an existing established identity provider rather than implementing authentication from scratch yourself.

Here are instructions for some popular identity providers.

<a name="section-1735"></a>

#### Auth0

Auth0 enables MCP clients to securely connect to MCP servers by providing metadata discovery, CIMD registration, API security, and token exchange for first- and third-party tool calls.

- [Guide to configuring Auth0 for MCP authorization](https://github.com/openai/openai-mcpkit/blob/main/python-authenticated-mcp-server-scaffold/README.md#2-configure-auth0-authentication)
- [Auth0 securing MCP servers overview](https://auth0.com/ai/docs/mcp/intro/overview)
- [Auth0 securing MCP servers quickstart guides](https://auth0.com/ai/docs/mcp/get-started/overview)

<a name="section-1736"></a>

#### Hosted provider example (Stytch)

- [Provider guide to MCP authorization](https://stytch.com/docs/guides/connected-apps/mcp-server-overview)
- [MCP authorization overview](https://stytch.com/blog/MCP-authentication-and-authorization-guide/)
- [Authentication guide for ChatGPT UI](https://stytch.com/blog/guide-to-authentication-for-the-openai-apps-sdk/)

<a name="section-1737"></a>

#### Implementing token verification

When the OAuth flow finishes, ChatGPT directly attaches the access token it received to subsequent MCP requests (`Authorization: Bearer …`). Once a request reaches your MCP server you must assume the token is untrusted and perform the full set of resource-server checks yourself—signature validation, issuer and audience matching, expiry, replay considerations, and scope enforcement. That responsibility sits with you, not with ChatGPT.

In practice you should:

- Fetch the signing keys published by your authorization server (usually via JWKS) and verify the token’s signature and `iss`.
- Deny tokens that have expired or have not yet become valid (`exp`/`nbf`).
- Confirm the token was minted for your server (`aud` or the `resource` claim) and contains the scopes you marked as required.
- Run any server-specific policy checks, then either attach the resolved identity to the request context or return a `401` with a `WWW-Authenticate` challenge.

If verification fails, respond with `401 Unauthorized` and a `WWW-Authenticate` header that points back to your protected-resource metadata. This tells the client to run the OAuth flow again.

<a name="section-1738"></a>

#### SDK token verification primitives

Both Python and TypeScript MCP software development kits include helpers so you do not have to wire this from scratch.

- [Python](https://github.com/modelcontextprotocol/python-sdk?tab=readme-ov-file#authentication)
- [TypeScript](https://github.com/modelcontextprotocol/typescript-sdk?tab=readme-ov-file#proxy-authorization-requests-upstream)

<a name="section-1739"></a>

#### Support multiple accounts

Multi-account lets users connect more than one account to the same plugin—for example, personal and work accounts. OpenAI routes each tool call using the selected connection’s authenticated credentials. Users can connect multiple accounts without a profile tool. To help users distinguish connections and recognize the same profile after reconnection, provide an authenticated profile tool with a stable ID and useful display metadata.

<a name="section-1740"></a>

#### How multi-account works for users

Users can connect additional accounts from the plugin’s settings page. All connected accounts are available to the model, which selects the relevant account or accounts when invoking tools based on the user’s request. Each tool call uses the selected account’s credentials and permissions.

<a name="section-1741"></a>

#### Improve account identification

To help OpenAI recognize connected profiles and show useful labels:

- Provide an authenticated profile tool that returns an opaque ID uniquely and stably identifying the profile represented by the request’s credentials. This lets OpenAI recognize the same profile across reconnections and distinguish it from other profiles. A field named `id` is useful for this only if its value meets those guarantees.
- Designate the profile tool in MCP metadata so OpenAI can discover which tool to call for authenticated profile information.

When profile information is needed, OpenAI discovers the designated tool at runtime, calls it with the connection’s credentials, and validates the response before using the profile data. Without a profile tool, users can still connect accounts, but account labels, recognition, or duplicate detection may be less reliable. If you declare a profile tool, return a valid identity; an invalid response can prevent account connection.

<a name="section-1742"></a>

#### Define a stable profile identity

A profile identifies the identity represented by the request’s authenticated credentials. Your service defines which profiles can be connected independently; this contract does not prescribe your service’s organization or authorization model.

Return an opaque profile ID that is unique within your app. The same profile must retain its ID across token refresh and reconnection; distinct profiles must have distinct IDs. OpenAI compares these IDs without interpreting their contents.

Use an existing immutable, opaque provider ID when it identifies the full profile. Otherwise, assign an opaque ID once, persist its association with that profile, and retrieve the same ID on future requests. Keep any internal relationships in your service; do not encode names, email addresses, or organizational relationships into the returned ID.

Your `id` must:

- Be a non-empty, non-whitespace string. Serialize numeric provider IDs as strings.
- Remain the same for the same profile across token refresh, reconnect, and scope upgrades.
- Differ for distinct profiles that can connect through the app.
- Remain unchanged when the profile’s email, name, or display label changes.
- Never be reassigned to a different profile after deletion.

Do not generate a new ID per login, token, session, or tool call. Keep email and editable names in display metadata: an email address that can change or be reassigned cannot serve as the stable profile ID. For Google OIDC, use the stable `sub` rather than the email claim; Google documents that email may change while `sub` remains unchanged and is never reused. See [Google identity documentation](https://developers.google.com/identity/openid-connect/openid-connect#an-id-tokens-payload).

Preserve existing profile IDs when updating your integration. A display-name change, new token, or new connection must not create a new profile identity.

<a name="section-1743"></a>

#### Implement and declare your profile tool

Expose an authenticated, read-only tool that accepts an empty argument object and returns the current profile. The tool may be named `get_profile`, `whoami`, or another name; its metadata identifies it as the profile tool for runtime discovery. The response must satisfy the identity requirements below so OpenAI can use it correctly.

- Resolve identity from the request’s validated credentials.
- Make the operation read-only and available with the normal connection’s permissions.
- Return exactly one profile: the profile represented by the current request’s credentials.
- Do not require the caller to supply a user ID, email, or account selector.
- On authentication failure, return the appropriate auth error instead of a placeholder ID or another account’s profile.

The profile response must conform to this JSON Schema:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "id": {
      "type": "string",
      "minLength": 1,
      "pattern": "\\S",
      "description": "Opaque profile identifier, unique within this app and unchanged across token refresh, reconnection, and display-metadata changes. Never reassigned to another profile."
    },
    "name": {
      "type": "string",
      "description": "Display name for the authenticated profile."
    },
    "email": {
      "type": "string",
      "description": "Email address for display; not used as the profile identity."
    },
    "nickname": {
      "type": "string",
      "description": "A useful label that helps users distinguish connected profiles."
    }
  },
  "required": ["id"],
  "additionalProperties": false
}
```

The response must contain a non-empty, non-whitespace string `id`. Display fields are optional. The tool’s metadata tells OpenAI where to retrieve profile information; the response identifies the profile represented by the current credentials.

Schema validation checks whether a response has the structure and field types needed for profile handling. Your service must also guarantee ID uniqueness, stability, and correct credential scoping; neither metadata nor a passing schema check proves those behavioral properties.

Include `name`, `email`, and/or `nickname` when available so users can distinguish profiles. Omit unavailable optional values; do not invent them or add unrelated personal data. Put useful human-readable context in `nickname` rather than in the ID.

Mark the tool with `_meta["openai/profile"]: true` and publish the profile response schema as its `outputSchema`. The marker tells OpenAI which tool supplies profile information; it does not enable the feature or grant eligibility. An absent or false marker means this tool is not designated as a profile source through this mechanism. Strings, numbers, and null are invalid marker values.

```json
{
  "name": "get_profile",
  "description": "Return the profile represented by this request's authenticated credentials. The opaque id is unique within this app and remains unchanged across token refresh, reconnection, and display-metadata changes.",
  "inputSchema": {
    "type": "object",
    "properties": {},
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "id": {
        "type": "string",
        "minLength": 1,
        "pattern": "\\S",
        "description": "Opaque profile identifier, unique within this app and unchanged across token refresh, reconnection, and display-metadata changes. Never reassigned to another profile."
      },
      "name": {
        "type": "string",
        "description": "Display name for the authenticated profile."
      },
      "email": {
        "type": "string",
        "description": "Email address for display; not used as the profile identity."
      },
      "nickname": {
        "type": "string",
        "description": "A useful label that helps users distinguish connected profiles."
      }
    },
    "required": ["id"],
    "additionalProperties": false
  },
  "annotations": {
    "readOnlyHint": true,
    "destructiveHint": false,
    "openWorldHint": false
  },
  "securitySchemes": [
    {
      "type": "oauth2",
      "scopes": []
    }
  ],
  "_meta": {
    "openai/profile": true
  }
}
```

Use your integration’s actual OAuth scopes if profile access requires them. The declaration does not implement authentication; the server must validate credentials and enforce permissions. See [Implementing token verification](codex-manual--part-5.md#section-1737) and the [tool reference](https://developers.openai.com/plugins/reference).

Return the profile in `structuredContent` so it can be validated against `outputSchema`. For compatibility, also include the same profile serialized as JSON in a text content item:

```json
{
  "content": [
    {
      "type": "text",
      "text": "{\"id\":\"prf_8d7e4b19\",\"name\":\"Alex Chen\",\"email\":\"alex@example.com\",\"nickname\":\"Alex — Moonwaffle work\"}"
    }
  ],
  "structuredContent": {
    "id": "prf_8d7e4b19",
    "name": "Alex Chen",
    "email": "alex@example.com",
    "nickname": "Alex — Moonwaffle work"
  },
  "isError": false
}
```

Use a single JSON object with profile fields at the top level.

**Already have a profile tool?** Keep its name, add the profile metadata declaration, and return the standard profile response. If the existing response has a different shape, adapt it on your server or expose a small wrapper tool that conforms to the schema. The standard integration path uses the same declaration and response shape for every app.

<a name="section-1744"></a>

#### Concrete example: Persistent Moonwaffle profiles

Suppose Moonwaffle, a fictional service, lets Alex connect two profiles independently. Moonwaffle stores a different opaque ID for each profile. Request credentials resolve to one of those stored profiles, and the profile tool returns its existing ID.

**Example stored profiles.** The labels can change; the identifiers remain the same:

```text
Alex — Moonwaffle personal: prf_42a9c6e0
Alex — Moonwaffle work:     prf_8d7e4b19
```

These example IDs do not encode profile labels or internal relationships. They are persisted once per profile and reused across reconnection, token refresh, and changes to email or display name.

For the Java handler, use `com.auth0:java-jwt:4.5.0` and `com.fasterxml.jackson.core:jackson-databind:2.18.11`.

**Build the response from the authenticated profile.** These examples show handler logic you can connect to your MCP SDK.

`loadAuthenticatedProfile` is your application’s integration code: it validates the request credentials, enforces the permissions associated with those credentials, and retrieves the corresponding profile’s persisted ID and display metadata. `requestContext` comes from your server’s request handling; it is not a model-supplied tool argument.

`load_authenticated_profile` is your application’s integration code: it validates the request credentials, enforces the permissions associated with those credentials, and retrieves the corresponding profile’s persisted ID and display metadata. `request_context` comes from your server’s request handling; it is not a model-supplied tool argument.

`loadAuthenticatedProfile` validates the request credentials and loads the corresponding persisted profile. Pass the token from your server's request context, not from model-supplied tool arguments. The complete local example uses `github.com/golang-jwt/jwt/v5` and a temporary profile file; connect your production handler to your auth provider and persistent storage.

```typescript
async function getProfile(requestContext: { token: string }) {
  // Your auth/provider integration validates credentials and loads
  // the existing profile. Auth failures use normal MCP auth handling.
  const account = await loadAuthenticatedProfile(requestContext);
  const id = account.profileId;

  if (typeof id !== "string" || id.trim().length === 0) {
    return {
      isError: true,
      content: [{ type: "text", text: "Profile identity unavailable." }],
    };
  }

  // Return the persisted ID unchanged; do not generate an ID per call.
  const profile = {
    id,
    ...(typeof account.name === "string" ? { name: account.name } : {}),
    ...(typeof account.email === "string" ? { email: account.email } : {}),
    ...(typeof account.nickname === "string"
      ? { nickname: account.nickname }
      : {}),
  };

  return {
    isError: false,
    structuredContent: profile,
    content: [{ type: "text", text: JSON.stringify(profile) }],
  };
}
```

```python
import json
from pathlib import Path

import jwt


def load_authenticated_profile(token: str, key: bytes, profile_path: Path) -> dict:
    identity = jwt.decode(
        token,
        key,
        algorithms=["HS256"],
        issuer="docs-example",
        audience="profile-tool",
        options={"require": ["iss", "aud", "sub", "exp"]},
    )
    if not isinstance(identity["sub"], str) or not identity["sub"].strip():
        raise ValueError("Authenticated subject unavailable")
    account = json.loads(profile_path.read_text(encoding="utf-8"))
    if account.get("subject") != identity["sub"]:
        raise ValueError("Authenticated profile not found")
    return account


def get_profile(token: str, key: bytes, profile_path: Path) -> dict:
    # Authentication failures propagate to the server's normal MCP auth handling.
    account = load_authenticated_profile(token, key, profile_path)
    profile_id = account.get("profileId")
    if not isinstance(profile_id, str) or not profile_id.strip():
        return {
            "isError": True,
            "content": [{"type": "text", "text": "Profile identity unavailable."}],
        }
    profile = {"id": profile_id}
    for field in ("name", "email", "nickname"):
        if isinstance(account.get(field), str):
            profile[field] = account[field]
    return {
        "isError": False,
        "structuredContent": profile,
        "content": [
            {"type": "text", "text": json.dumps(profile, separators=(",", ":"))}
        ],
    }
```

```go
func (service profileService) getProfile(token string) (map[string]any, error) {
	account, err := service.loadAuthenticatedProfile(token)
	if err != nil {
		return nil, err
	}
	id, ok := account["profileId"].(string)
	if !ok || strings.TrimSpace(id) == "" {
		return map[string]any{"isError": true, "content": []map[string]string{{"type": "text", "text": "Profile identity unavailable."}}}, nil
	}
	// Return the persisted ID unchanged, including across repeated requests.
	profile := map[string]string{"id": id}
	for _, field := range []string{"name", "email", "nickname"} {
		if value, ok := account[field].(string); ok {
			profile[field] = value
		}
	}
	text, err := json.Marshal(profile)
	if err != nil {
		return nil, err
	}
	return map[string]any{"isError": false, "structuredContent": profile, "content": []map[string]string{{"type": "text", "text": string(text)}}}, nil
}
```

```java
import com.auth0.jwt.JWT;
import com.auth0.jwt.algorithms.Algorithm;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.nio.file.*;
import java.security.SecureRandom;
import java.time.Instant;
import java.util.*;



static final ObjectMapper JSON = new ObjectMapper();

static Map<String, Object> getProfile(String token) throws Exception {
  // Your auth provider validates credentials and loads the persisted account.
  // Let authentication failures follow the server's normal MCP auth handling.
  var account = loadAuthenticatedProfile(token);
  var id = account.get("profileId");
  if (!(id instanceof String) || ((String) id).isBlank()) {
    return Map.of(
        "isError",
        true,
        "content",
        List.of(Map.of("type", "text", "text", "Profile identity unavailable.")));
  }
  var profile = new LinkedHashMap<String, Object>();
  profile.put("id", id);
  for (String field : List.of("name", "email", "nickname")) {
    if (account.get(field) instanceof String) profile.put(field, account.get(field));
  }
  return Map.of(
      "isError",
      false,
      "structuredContent",
      profile,
      "content",
      List.of(Map.of("type", "text", "text", JSON.writeValueAsString(profile))));
}
```

```csharp
using System.IdentityModel.Tokens.Jwt;
using System.Security.Claims;
using System.Security.Cryptography;
using System.Text.Json;
using Microsoft.IdentityModel.Tokens;

internal static async Task<JsonElement> LoadAuthenticatedProfileAsync(
    string token, byte[] key, string profilePath)
{
    var handler = new JwtSecurityTokenHandler { MapInboundClaims = false };
    ClaimsPrincipal identity = handler.ValidateToken(token, new TokenValidationParameters
    {
        ValidateIssuerSigningKey = true,
        IssuerSigningKey = new SymmetricSecurityKey(key),
        ValidAlgorithms = [SecurityAlgorithms.HmacSha256],
        ValidateIssuer = true,
        ValidIssuer = "docs-example",
        ValidateAudience = true,
        ValidAudience = "profile-tool",
        ValidateLifetime = true,
        RequireExpirationTime = true,
        RequireSignedTokens = true,
        ClockSkew = TimeSpan.Zero,
    }, out _);
    string? subject = identity.FindFirst("sub")?.Value;
    if (string.IsNullOrWhiteSpace(subject))
    {
        throw new SecurityTokenValidationException("Authenticated subject unavailable");
    }
    var account = JsonSerializer.Deserialize<JsonElement>(await File.ReadAllTextAsync(profilePath));
    if (account.ValueKind != JsonValueKind.Object ||
        !account.TryGetProperty("subject", out JsonElement owner) ||
        owner.ValueKind != JsonValueKind.String ||
        !string.Equals(owner.GetString(), subject, StringComparison.Ordinal))
    {
        throw new UnauthorizedAccessException("Authenticated profile not found");
    }
    return account;
}

internal static async Task<object> GetProfileAsync(string token, byte[] key, string profilePath)
{
    var account = await LoadAuthenticatedProfileAsync(token, key, profilePath);
    if (!account.TryGetProperty("profileId", out JsonElement identity) ||
        identity.ValueKind != JsonValueKind.String || string.IsNullOrWhiteSpace(identity.GetString()))
    {
        return new
        {
            isError = true,
            content = new[] { new { type = "text", text = "Profile identity unavailable." } },
        };
    }
    var profile = new Dictionary<string, string> { ["id"] = identity.GetString()! };
    foreach (string field in new[] { "name", "email", "nickname" })
    {
        if (account.TryGetProperty(field, out JsonElement value) && value.ValueKind == JsonValueKind.String)
        {
            profile[field] = value.GetString()!;
        }
    }
    return new
    {
        isError = false,
        structuredContent = profile,
        content = new[] { new { type = "text", text = JsonSerializer.Serialize(profile) } },
    };
}
```

```ruby
require "json"

def get_profile(request_context)
  account = load_authenticated_profile(request_context.fetch(:token))
  id = account["profileId"]
  unless id.is_a?(String) && !id.strip.empty?
    return {
      isError: true,
      content: [
        {
          type: "text",
          text: "Profile identity unavailable."
        }
      ]
    }
  end

  # Return the persisted ID unchanged, including across repeated requests.
  profile = { id: id }
  %w[name email nickname].each do |field|
    profile[field.to_sym] = account[field] if account[field].is_a?(String)
  end
  {
    isError: false,
    structuredContent: profile,
    content: [
      {
        type: "text",
        text: JSON.generate(profile)
      }
    ]
  }
end
```

Register this handler with the metadata declaration and input/output schemas above. Your profile lookup must resolve the same stored profile for equivalent credentials and after reconnection. It must not create a fresh profile ID for each OAuth grant or session. All other tools must use the request’s credentials to enforce the same profile’s permissions.

**Verify identity behavior:**

| Test                                                                | Expected result                                                      |
| ------------------------------------------------------------------- | -------------------------------------------------------------------- |
| Moonwaffle work profile, called repeatedly                          | `prf_8d7e4b19` every time                                            |
| The same profile after token refresh, reconnect, or a scope upgrade | `prf_8d7e4b19`                                                       |
| The same profile after an email or display-label change             | `prf_8d7e4b19`; labels can change                                    |
| Moonwaffle personal profile                                         | `prf_42a9c6e0`, distinct from the work profile                       |
| The persisted profile ID is missing or blank                        | An error result; no invented identity or fallback to another profile |

The identity guarantee must hold across all profiles and future changes to your integration. Preserve it independently of display metadata, token contents, and connection lifecycle events.

<a name="section-1745"></a>

#### Testing and rollout

- **Local testing:** Start with a development tenant that issues short-lived tokens so you can iterate quickly.
- **Dogfood:** Once authentication works, gate access to trusted testers before rolling out broadly. You can require linking for specific tools or the entire MCP server.
- **Rotation:** Plan for token revocation, refresh, and scope changes. Your server should treat missing or stale tokens as unauthenticated and return a helpful error message.
- **OAuth debugging:** Use the [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) Auth settings to walk through each OAuth step and pinpoint where the flow breaks before you ship.

With authentication in place, you can expose user-specific data and write
actions to ChatGPT and Codex users.

<a name="section-1746"></a>

#### Triggering authentication UI

ChatGPT only surfaces its OAuth linking UI when your MCP server signals that OAuth is available or necessary.

Triggering the tool-level OAuth flow requires both metadata (`securitySchemes` and the resource metadata document) **and** runtime errors that carry `_meta["mcp/www_authenticate"]`. Without both halves ChatGPT will not show the linking UI for that tool.

1. **Publish resource metadata.** The MCP server must expose its OAuth configuration at a well-known URL such as `https://your-mcp.example.com/.well-known/oauth-protected-resource`.

2. **Describe each tool’s auth policy with `securitySchemes`.** Declaring `securitySchemes` per tool tells ChatGPT which tools require OAuth versus which can run anonymously. Stick to per-tool declarations even if the entire server uses the same policy; server-level defaults make it difficult to evolve individual tools later.

   Two scheme types are available today, and you can list more than one to express optional auth:
   - `noauth`: The tool is callable anonymously; ChatGPT can run it immediately.
   - `oauth2`: The tool needs an OAuth 2.0 access token; include the scopes you will request so the consent screen is accurate.

   If you omit the array entirely, the tool inherits whatever default the server advertises. Declaring both `noauth` and `oauth2` tells ChatGPT it can start with anonymous calls but that linking unlocks privileged behavior. Regardless of what you signal to the client, your server must still verify the token, scopes, and audience on every invocation.

   Example: public tool with optional authentication

   ```typescript

   ```

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";

const server = new McpServer({ name: "auth-example", version: "1.0.0" });

server.registerTool(
"search",
{
title: "Public Search",
description: "Search public documents.",
inputSchema: {
q: z.string(),
},
outputSchema: {},
_meta: {
securitySchemes: [
{ type: "noauth" },
{ type: "oauth2", scopes: ["search.read"] },
],
},
},
async ({ q }) => {
return {
content: [{ type: "text", text: `Results for ${q}` }],
structuredContent: {},
};
}
);

````

```python
import asyncio
from typing import Any

from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

server = Server("auth-example", version="1.0.0")


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="search",
            title="Public Search",
            description="Search public documents.",
            inputSchema={
                "type": "object",
                "properties": {"q": {"type": "string"}},
                "required": ["q"],
            },
            outputSchema={"type": "object", "properties": {}},
            _meta={
                "securitySchemes": [
                    {"type": "noauth"},
                    {"type": "oauth2", "scopes": ["search.read"]},
                ]
            },
        )
    ]


# Descriptor demonstration only. This response performs no document storage or
# authorization. A hosted app needs an authenticated HTTP transport and an OAuth
# provider enforcing these scopes; security metadata alone does not enforce them.


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> types.CallToolResult:
    if name != "search":
        raise ValueError(f"Unknown tool: {name}")
    value = arguments.get("q")
    if not isinstance(value, str):
        raise ValueError("q must be a string")
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=f"Results for {value}")],
        structuredContent={},
    )
````

```go
// Descriptor-only fixture; tool responses illustrate results without storage.

import (
	"context"
	"fmt"
	"log"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

type toolInput struct {
	Q *string `json:"q"`
}

func main() {
	server := mcp.NewServer(&mcp.Implementation{Name: "auth-example", Version: "1.0.0"}, nil)
	mcp.AddTool(server, &mcp.Tool{
		Name:        "search",
		Title:       "Public Search",
		Description: "Search public documents.",
		InputSchema: map[string]any{
			"type":       "object",
			"properties": map[string]any{"q": map[string]any{"type": "string"}},
			"required":   []string{"q"},
		},
		OutputSchema: map[string]any{"type": "object", "properties": map[string]any{}},
		Meta: mcp.Meta{
			"securitySchemes": []map[string]any{
				{"type": "noauth"},
				{
					"type":   "oauth2",
					"scopes": []string{"search.read"},
				},
			},
		},
	}, func(_ context.Context, _ *mcp.CallToolRequest, input toolInput) (*mcp.CallToolResult, struct{}, error) {
		if input.Q == nil {
			return nil, struct{}{}, fmt.Errorf("q must be a string")
		}
		return &mcp.CallToolResult{
			Content: []mcp.Content{&mcp.TextContent{Text: "Results for " + *input.Q}},
		}, struct{}{}, nil
	})

	// Descriptor demonstration: no document lookup or storage. Stdio is for
	// local MCP clients. A hosted ChatGPT app needs authenticated HTTP transport
	// and an OAuth provider enforcing the advertised scopes.
	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.transport.StdioServerTransportProvider;
import io.modelcontextprotocol.spec.McpSchema;
import java.io.FilterInputStream;
import java.io.IOException;
import java.util.List;
import java.util.Map;
import java.util.concurrent.CountDownLatch;

public final class AppsSdkAuthTriggeringAuthenticationUiExample {
  public static void main(String[] args) throws Exception {
    var closed = new CountDownLatch(1);
    var input =
        new FilterInputStream(System.in) {
          @Override
          public int read(byte[] bytes, int offset, int length) throws IOException {
            int count = super.read(bytes, offset, length);
            if (count == -1) closed.countDown();
            return count;
          }
        };

    var mapper = new JacksonMcpJsonMapper(JsonMapper.builder().build());
    var transport = new StdioServerTransportProvider(mapper, input, System.out);
    var tool =
        McpSchema.Tool.builder()
            .name("search")
            .title("Public Search")
            .description("Search public documents.")
            .inputSchema(
                mapper,
                """
                {"type":"object","properties":{"q":{"type":"string"}},"required":["q"]}
                """)
            .outputSchema(
                mapper,
                """
                {"type":"object","properties":{}}
                """)
            .meta(
                Map.of(
                    "securitySchemes",
                    List.of(
                        Map.of("type", "noauth"),
                        Map.of("type", "oauth2", "scopes", List.of("search.read")))))
            .build();
    var server =
        McpServer.sync(transport)
            .serverInfo("auth-example", "1.0.0")
            .capabilities(McpSchema.ServerCapabilities.builder().tools(false).build())
            .toolCall(
                tool,
                (exchange, request) -> {
                  if (request.arguments() == null
                      || !(request.arguments().get("q") instanceof String value)) {
                    return McpSchema.CallToolResult.builder()
                        .isError(true)
                        .addTextContent("q must be a string")
                        .build();
                  }
                  return McpSchema.CallToolResult.builder()
                      .addTextContent("Results for " + value)
                      .structuredContent(Map.of())
                      .isError(false)
                      .build();
                })
            .build();

    // Descriptor demonstration: no document storage or lookup. Stdio supports
    // local MCP clients. Hosted ChatGPT authentication requires an authenticated
    // HTTP transport and an OAuth provider enforcing the advertised scopes.
    try {
      closed.await();
    } finally {
      server.closeGracefully();
    }
  }
}
```

```csharp
using System;
using System.Text.Json;
using System.Threading.Tasks;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

// Keep stdout exclusively for the native SDK's MCP stdio messages.
var builder = Host.CreateApplicationBuilder();
builder.Logging.ClearProviders();
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

// JSON uses the MCP wire names explicitly, including _meta.securitySchemes.
var jsonOptions = new JsonSerializerOptions
{
    PropertyNamingPolicy = JsonNamingPolicy.CamelCase
};
var tool = JsonSerializer.Deserialize<Tool>("""
    {
      "name": "search",
      "title": "Public Search",
      "description": "Search public documents.",
      "inputSchema": {
        "type": "object",
        "properties": {
          "q": {
            "type": "string"
          }
        },
        "required": [
          "q"
        ]
      },
      "outputSchema": {
        "type": "object",
        "properties": {}
      },
      "_meta": {
        "securitySchemes": [
          {
            "type": "noauth"
          },
          {
            "type": "oauth2",
            "scopes": [
              "search.read"
            ]
          }
        ]
      }
    }
    """, jsonOptions) ?? throw new InvalidOperationException("Invalid tool descriptor.");

builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new Implementation { Name = "auth-example", Version = "1.0.0" };
})
.WithStdioServerTransport()
.WithListToolsHandler((request, cancellationToken) =>
    ValueTask.FromResult(new ListToolsResult { Tools = [tool] }))
.WithCallToolHandler((request, cancellationToken) =>
{
    var arguments = request.Params?.Arguments;
    if (request.Params?.Name != "search"
        || arguments is null
        || !arguments.TryGetValue("q", out var value)
        || value.ValueKind != JsonValueKind.String)
    {
        return ValueTask.FromResult(new CallToolResult
        {
            IsError = true,
            Content = [new TextContentBlock { Text = "Expected search with a string q." }]
        });
    }

    // Serializing the result preserves the explicit structuredContent: {}.
    var result = JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text = "Results for " + value.GetString() } },
        structuredContent = new { }
    }), jsonOptions) ?? throw new InvalidOperationException("Invalid tool result.");
    return ValueTask.FromResult(result);
});
```

```ruby
# Descriptor-only fixture; no document lookup or storage.
# The tool response below illustrates a successful response without performing it.

require "mcp"

class PublicSearchTool < MCP::Tool
  tool_name("search")
  title("Public Search")
  description("Search public documents.")
  input_schema(
    {
      type: "object",
      properties: { q: { type: "string" } },
      required: ["q"]
    }
  )
  output_schema(
    {
      type: "object",
      properties: {}
    }
  )
  meta(
    {
      securitySchemes: [
        { type: "noauth" },
        {
          type: "oauth2",
          scopes: ["search.read"]
        }
      ]
    }
  )

  def self.call(q:, **_context)
    raise ArgumentError, "q must be a string" unless q.is_a?(String)

    MCP::Tool::Response.new(
      [
        {
          type: "text",
          text: "Results for #{q}"
        }
      ],
      structured_content: {}
    )
  end
end

server = MCP::Server.new(
  name: "auth-example",
  version: "1.0.0",
  tools: [PublicSearchTool]
)
```

Example: tool that requires authentication

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";

const server = new McpServer({ name: "auth-example", version: "1.0.0" });

server.registerTool(
  "create_doc",
  {
    title: "Create Document",
    description: "Make a new doc in your account.",
    inputSchema: {
      title: z.string(),
    },
    outputSchema: {},
    _meta: {
      securitySchemes: [{ type: "oauth2", scopes: ["docs.write"] }],
    },
  },
  async ({ title }) => {
    return {
      content: [{ type: "text", text: `Created doc: ${title}` }],
      structuredContent: {},
    };
  }
);
```

```python
import asyncio
from typing import Any

from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

server = Server("auth-example", version="1.0.0")


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="create_doc",
            title="Create Document",
            description="Make a new doc in your account.",
            inputSchema={
                "type": "object",
                "properties": {"title": {"type": "string"}},
                "required": ["title"],
            },
            outputSchema={"type": "object", "properties": {}},
            _meta={"securitySchemes": [{"type": "oauth2", "scopes": ["docs.write"]}]},
        )
    ]


# Descriptor demonstration only. This response performs no document storage or
# authorization. A hosted app needs an authenticated HTTP transport and an OAuth
# provider enforcing these scopes; security metadata alone does not enforce them.


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> types.CallToolResult:
    if name != "create_doc":
        raise ValueError(f"Unknown tool: {name}")
    value = arguments.get("title")
    if not isinstance(value, str):
        raise ValueError("title must be a string")
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=f"Created doc: {value}")],
        structuredContent={},
    )
```

```go
// Descriptor-only fixture; tool responses illustrate results without storage.

import (
	"context"
	"fmt"
	"log"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

type toolInput struct {
	Title *string `json:"title"`
}

func main() {
	server := mcp.NewServer(&mcp.Implementation{Name: "auth-example", Version: "1.0.0"}, nil)
	mcp.AddTool(server, &mcp.Tool{
		Name:        "create_doc",
		Title:       "Create Document",
		Description: "Make a new doc in your account.",
		InputSchema: map[string]any{
			"type":       "object",
			"properties": map[string]any{"title": map[string]any{"type": "string"}},
			"required":   []string{"title"},
		},
		OutputSchema: map[string]any{"type": "object", "properties": map[string]any{}},
		Meta:         mcp.Meta{"securitySchemes": []map[string]any{{"type": "oauth2", "scopes": []string{"docs.write"}}}},
	}, func(_ context.Context, _ *mcp.CallToolRequest, input toolInput) (*mcp.CallToolResult, struct{}, error) {
		if input.Title == nil {
			return nil, struct{}{}, fmt.Errorf("title must be a string")
		}
		return &mcp.CallToolResult{
			Content: []mcp.Content{&mcp.TextContent{Text: "Created doc: " + *input.Title}},
		}, struct{}{}, nil
	})

	// Descriptor demonstration: no document lookup or storage. Stdio is for
	// local MCP clients. A hosted ChatGPT app needs authenticated HTTP transport
	// and an OAuth provider enforcing the advertised scopes.
	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.transport.StdioServerTransportProvider;
import io.modelcontextprotocol.spec.McpSchema;
import java.io.FilterInputStream;
import java.io.IOException;
import java.util.List;
import java.util.Map;
import java.util.concurrent.CountDownLatch;

public final class AppsSdkAuthTriggeringAuthenticationUi2Example {
  public static void main(String[] args) throws Exception {
    var closed = new CountDownLatch(1);
    var input =
        new FilterInputStream(System.in) {
          @Override
          public int read(byte[] bytes, int offset, int length) throws IOException {
            int count = super.read(bytes, offset, length);
            if (count == -1) closed.countDown();
            return count;
          }
        };

    var mapper = new JacksonMcpJsonMapper(JsonMapper.builder().build());
    var transport = new StdioServerTransportProvider(mapper, input, System.out);
    var tool =
        McpSchema.Tool.builder()
            .name("create_doc")
            .title("Create Document")
            .description("Make a new doc in your account.")
            .inputSchema(
                mapper,
                """
                {"type":"object","properties":{"title":{"type":"string"}},"required":["title"]}
                """)
            .outputSchema(
                mapper,
                """
                {"type":"object","properties":{}}
                """)
            .meta(
                Map.of(
                    "securitySchemes",
                    List.of(Map.of("type", "oauth2", "scopes", List.of("docs.write")))))
            .build();
    var server =
        McpServer.sync(transport)
            .serverInfo("auth-example", "1.0.0")
            .capabilities(McpSchema.ServerCapabilities.builder().tools(false).build())
            .toolCall(
                tool,
                (exchange, request) -> {
                  if (request.arguments() == null
                      || !(request.arguments().get("title") instanceof String value)) {
                    return McpSchema.CallToolResult.builder()
                        .isError(true)
                        .addTextContent("title must be a string")
                        .build();
                  }
                  return McpSchema.CallToolResult.builder()
                      .addTextContent("Created doc: " + value)
                      .structuredContent(Map.of())
                      .isError(false)
                      .build();
                })
            .build();

    // Descriptor demonstration: no document storage or lookup. Stdio supports
    // local MCP clients. Hosted ChatGPT authentication requires an authenticated
    // HTTP transport and an OAuth provider enforcing the advertised scopes.
    try {
      closed.await();
    } finally {
      server.closeGracefully();
    }
  }
}
```

```csharp
using System;
using System.Text.Json;
using System.Threading.Tasks;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

// Keep stdout exclusively for the native SDK's MCP stdio messages.
var builder = Host.CreateApplicationBuilder();
builder.Logging.ClearProviders();
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

// JSON uses the MCP wire names explicitly, including _meta.securitySchemes.
var jsonOptions = new JsonSerializerOptions
{
    PropertyNamingPolicy = JsonNamingPolicy.CamelCase
};
var tool = JsonSerializer.Deserialize<Tool>("""
    {
      "name": "create_doc",
      "title": "Create Document",
      "description": "Make a new doc in your account.",
      "inputSchema": {
        "type": "object",
        "properties": {
          "title": {
            "type": "string"
          }
        },
        "required": [
          "title"
        ]
      },
      "outputSchema": {
        "type": "object",
        "properties": {}
      },
      "_meta": {
        "securitySchemes": [
          {
            "type": "oauth2",
            "scopes": [
              "docs.write"
            ]
          }
        ]
      }
    }
    """, jsonOptions) ?? throw new InvalidOperationException("Invalid tool descriptor.");

builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new Implementation { Name = "auth-example", Version = "1.0.0" };
})
.WithStdioServerTransport()
.WithListToolsHandler((request, cancellationToken) =>
    ValueTask.FromResult(new ListToolsResult { Tools = [tool] }))
.WithCallToolHandler((request, cancellationToken) =>
{
    var arguments = request.Params?.Arguments;
    if (request.Params?.Name != "create_doc"
        || arguments is null
        || !arguments.TryGetValue("title", out var value)
        || value.ValueKind != JsonValueKind.String)
    {
        return ValueTask.FromResult(new CallToolResult
        {
            IsError = true,
            Content = [new TextContentBlock { Text = "Expected create_doc with a string title." }]
        });
    }

    // Serializing the result preserves the explicit structuredContent: {}.
    var result = JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text = "Created doc: " + value.GetString() } },
        structuredContent = new { }
    }), jsonOptions) ?? throw new InvalidOperationException("Invalid tool result.");
    return ValueTask.FromResult(result);
});
```

```ruby
# Descriptor-only fixture; no document lookup or storage.
# The tool response below illustrates a successful response without performing it.

require "mcp"

class CreateDocTool < MCP::Tool
  tool_name("create_doc")
  title("Create Document")
  description("Make a new doc in your account.")
  input_schema(
    {
      type: "object",
      properties: { title: { type: "string" } },
      required: ["title"]
    }
  )
  output_schema(
    {
      type: "object",
      properties: {}
    }
  )
  meta(
    {
      securitySchemes: [
        {
          type: "oauth2",
          scopes: ["docs.write"]
        }
      ]
    }
  )

  def self.call(title:, **_context)
    raise ArgumentError, "title must be a string" unless title.is_a?(String)

    MCP::Tool::Response.new(
      [
        {
          type: "text",
          text: "Created doc: #{title}"
        }
      ],
      structured_content: {}
    )
  end
end

server = MCP::Server.new(
  name: "auth-example",
  version: "1.0.0",
  tools: [CreateDocTool]
)
```

3. **Check tokens inside the tool handler and emit `_meta["mcp/www_authenticate"]`** when you want ChatGPT to trigger the authentication UI. Inspect the token and verify issuer, audience, expiry, and scopes. If no valid token is present, return an error result that includes `_meta["mcp/www_authenticate"]` and make sure the value contains both an `error` and `error_description` parameter. This `WWW-Authenticate` payload is what actually triggers the tool-level OAuth UI once steps 1 and 2 are in place. When a challenge prompts reauthorization, your provider can [preserve the user's existing login context](codex-manual--part-5.md#section-1725) during that flow.

   Example

   ```json
   {
     "jsonrpc": "2.0",
     "id": 4,
     "result": {
       "content": [
         {
           "type": "text",
           "text": "Authentication required: no access token provided."
         }
       ],
       "_meta": {
         "mcp/www_authenticate": [
           "'Bearer resource_metadata=\"https://your-mcp.example.com/.well-known/oauth-protected-resource\", error=\"insufficient_scope\", error_description=\"You need to login to continue\"'"
         ]
       },
       "isError": true
     }
   }
   ```

<a name="section-1747"></a>

### Brainstorm plugin use cases

Source: [Brainstorm plugin use cases](https://developers.openai.com/plugins/plan/use-case.md)

Start by listing the things people will expect your plugin to do. The plugin's
name, description, skills, tools, and connection to an existing product all
create expectations. Your implementation should cover those expectations or
have a deliberate reason not to.

This work determines what belongs in the plugin:

- Add a **skill** when instructions, examples, or bundled resources can guide
  the model through the workflow.
- Add an **MCP server** when the workflow needs live data, authentication,
  controlled tools, or code that runs on infrastructure you operate.
- Add **UI to the MCP server** only when visual interaction materially improves
  part of the workflow.

<a name="section-1748"></a>

#### Start from user expectations

Imagine that a person has installed your plugin but has not read its
documentation. What would they reasonably ask it to do?

Gather likely requests from:

- Tasks people already complete in your product or service.
- User interviews, support requests, search queries, and feature requests.
- Common terms people use for your product, data, and workflows.
- Existing workarounds that require copying data between tools.
- The plugin name, listing, and starter prompts.

Include direct requests that name your plugin and indirect requests that state
the goal. For example, a project-management plugin might need to handle both
“Show my Acme launch board” and “What is blocking the launch?”

Do not limit the brainstorm to workflows that fit your current API. First
capture what people will expect. Then compare those expectations with what you
can support safely and reliably.

<a name="section-1749"></a>

#### Build a use-case inventory

For each use case, record:

| Field             | Question to answer                                                         |
| ----------------- | -------------------------------------------------------------------------- |
| User goal         | What is the person trying to accomplish?                                   |
| Example requests  | How might they ask directly or indirectly?                                 |
| Expected result   | What would make the interaction successful?                                |
| Required context  | What information, account access, or prior state is needed?                |
| Plugin capability | Can a skill handle it, or does it need an MCP tool?                        |
| Safety boundary   | Could it expose data, change state, spend money, or affect another person? |
| Support decision  | Will the first version support it, defer it, or intentionally exclude it?  |

Group requests that share the same goal. “List my open tasks,” “What do I need
to do today?” and “Show overdue work” may belong to one task-review use case
with different filters rather than three unrelated features.

<a name="section-1750"></a>

#### Check coverage

Review every expectation against the proposed plugin capabilities:

1. Confirm that each supported use case has a complete path from request to
   useful result.
2. Identify missing skills, tools, data, permissions, or error states.
3. Look for tools that expose technical operations without completing a
   recognizable user goal.
4. Verify that write actions include appropriate authorization and confirmation.
5. Check that the plugin can explain what it cannot do and offer a useful next
   step.

A plugin should not imply broad capability while supporting only a narrow
slice of the expected workflow. If users can create projects but cannot list,
inspect, or update them, either add the missing coverage or narrow the plugin's
positioning.

<a name="section-1751"></a>

#### Document intentional exclusions

You do not need to implement every imaginable request. You should have a good
reason for each important exclusion, such as:

- The action would create unacceptable safety or privacy risk.
- The underlying product or API does not support it reliably.
- The workflow requires permissions that the plugin cannot verify.
- The result would be misleading without information the plugin cannot access.
- The use case is out of scope for the first release and the plugin's listing
  sets that expectation.

Record these decisions. They should inform skill boundaries, tool
descriptions, refusal behavior, test cases, and public listing copy.

<a name="section-1752"></a>

#### Turn use cases into build decisions

For each supported use case, choose the smallest implementation that can
complete it:

- [Build a skill](https://developers.openai.com/plugins/build/skills) for repeatable instructions and
  resources.
- [Build an MCP server](https://developers.openai.com/plugins/build/mcp-server) for live data and
  controlled actions.
- [Add UI to the MCP server](https://developers.openai.com/plugins/build/chatgpt-ui) when people need to
  inspect, compare, edit, confirm, or navigate structured information.

Keep the use-case inventory as a test plan. Add representative direct,
indirect, edge-case, and out-of-scope requests, then verify that the finished
plugin behaves as intended for each one.

If the plugin needs live data or controlled actions, continue with
[Define tools](https://developers.openai.com/plugins/plan/tools).

<a name="section-1753"></a>

### Build an MCP server

Source: [Build an MCP server](https://developers.openai.com/plugins/build/mcp-server.md)

Add an MCP server when a plugin use case needs live data, authentication,
controlled actions, or code that runs on infrastructure you operate. The
server defines the tools available to ChatGPT and Codex. It does not need to
return custom UI.

Start from the supported goals in your
[use-case inventory](https://developers.openai.com/plugins/plan/use-case). Each tool should help complete a
recognizable user goal and should expose only the data and actions required for
that goal.

Build the tools first. After the server works without custom UI, you can [add
UI to the MCP server](https://developers.openai.com/plugins/build/chatgpt-ui) for workflows that need
visual interaction.

<a name="section-1754"></a>

#### Choose an MCP software development kit

The official software development kits provide schema helpers, server scaffolding, and streamable
HTTP transport:

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk),
  published as `@modelcontextprotocol/sdk`.
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk), published
  as `mcp`.

Install the SDK that matches your server stack:

```bash
# TypeScript
npm install @modelcontextprotocol/sdk zod

# Python
pip install mcp
```

For these examples, use Python 3.11 or later and install the SDK with `python -m pip install mcp==1.30.0`. Save one example as `server.py` and run `python server.py`. In MCP Inspector, connect to `http://localhost:3000/mcp`.

For the Ruby examples, use Ruby 3.3 and install `mcp` version `1.10.0`, `rackup` version `2.3`, and `webrick`. Save one complete server example as `main.rb`, then run `ruby main.rb`. It listens for Streamable HTTP requests at `http://localhost:3000/mcp`.

For the Go examples, use Go 1.26 or later and install `github.com/modelcontextprotocol/go-sdk` version `v1.8.0` in your Go module. Save one complete server example as `main.go`, then run `go run .`. It listens for Streamable HTTP requests at `http://localhost:3000/mcp`.

Use Java 17 or later. Add these Maven dependencies to your project.

- `io.modelcontextprotocol.sdk:mcp-core:1.1.5`
- `io.modelcontextprotocol.sdk:mcp-json-jackson2:1.1.5`
- `org.eclipse.jetty.ee10:jetty-ee10-servlet:12.0.41`

Save one example in a `.java` file named after its public class. Run the class's `main` method, then connect to `http://localhost:3000/mcp` in MCP Inspector.

<a name="section-1755"></a>

#### Create the server

Create an MCP server with a stable name and version:

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";

const server = new McpServer({
  name: "acme-projects",
  version: "1.0.0",
});
```

```python
from mcp.server.fastmcp import FastMCP

server = FastMCP("acme-projects", port=3000, stateless_http=True, json_response=True)

if __name__ == "__main__":
    server.run(transport="streamable-http")
```

```go
package main

import (
	"context"
	"errors"
	"fmt"
	"github.com/modelcontextprotocol/go-sdk/mcp"
	"log"
	"net"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"
)

func main() {
	ctx, cancel := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer cancel()
	server := mcp.NewServer(&mcp.Implementation{Name: "acme-projects", Version: "1.0.0"}, nil)
	handler := mcp.NewStreamableHTTPHandler(func(*http.Request) *mcp.Server { return server }, &mcp.StreamableHTTPOptions{Stateless: true, JSONResponse: true})
	mux := http.NewServeMux()
	mux.Handle("/mcp", handler)
	port := "3000"
	listener, err := net.Listen("tcp", "127.0.0.1:"+port)
	if err != nil {
		log.Fatal(err)
	}
	httpServer := &http.Server{Handler: mux, ReadHeaderTimeout: 5 * time.Second}
	fmt.Println("Listening on http://" + listener.Addr().String())
	shutdownDone := make(chan struct{})
	go func() {
		defer close(shutdownDone)
		<-ctx.Done()
		shutdownCtx, stop := context.WithTimeout(context.Background(), 5*time.Second)
		defer stop()
		if err := httpServer.Shutdown(shutdownCtx); err != nil {
			log.Print(err)
		}
	}()
	if err := httpServer.Serve(listener); err != nil && !errors.Is(err, http.ErrServerClosed) {
		log.Fatal(err)
	}
	<-shutdownDone
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpStatelessSyncServer;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.HttpServletStatelessServerTransport;
import io.modelcontextprotocol.spec.McpSchema;
import java.util.List;
import org.eclipse.jetty.ee10.servlet.ServletContextHandler;
import org.eclipse.jetty.ee10.servlet.ServletHolder;
import org.eclipse.jetty.server.Server;
import org.eclipse.jetty.server.ServerConnector;

public final class AppsSdkMcpCreateTheServer {
  public static McpStatelessSyncServer createServer(HttpServletStatelessServerTransport transport) {
    return McpServer.sync(transport)
        .serverInfo("acme-projects", "1.0.0")
        .capabilities(McpSchema.ServerCapabilities.builder().tools(false).build())
        .build();
  }

  private AppsSdkMcpCreateTheServer() {}

  public static void main(String[] args) throws Exception {
    var mapper = new JacksonMcpJsonMapper(JsonMapper.builder().build());
    var transport =
        HttpServletStatelessServerTransport.builder()
            .jsonMapper(mapper)
            .messageEndpoint("/mcp")
            .securityValidator(
                DefaultServerTransportSecurityValidator.builder()
                    .allowedHosts(List.of("localhost:*", "127.0.0.1:*"))
                    .allowedOrigins(List.of("http://localhost:6274", "http://127.0.0.1:6274"))
                    .build())
            .build();
    var server = createServer(transport);
    var httpServer = new Server();
    var connector = new ServerConnector(httpServer);
    connector.setHost("127.0.0.1");
    connector.setPort(3000);
    httpServer.addConnector(connector);
    var context = new ServletContextHandler();
    context.setContextPath("/");
    context.addServlet(new ServletHolder(transport), "/mcp");
    httpServer.setHandler(context);
    try {
      httpServer.start();
      System.out.println(
          "MCP server listening at http://127.0.0.1:" + connector.getLocalPort() + "/mcp");
      httpServer.join();
    } finally {
      try {
        server.closeGracefully().block();
      } finally {
        httpServer.stop();
      }
    }
  }
}
```

```csharp
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Http;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

// From src/content/platform/dotnet-examples:
// dotnet run -- apps-sdk-mcp-server-create-the-server
// MCP endpoint: http://localhost:3000/mcp

WebApplicationBuilder builder = WebApplication.CreateBuilder();
builder.WebHost.UseUrls("http://127.0.0.1:3000");
builder.Logging.ClearProviders();

builder.Services
    .AddMcpServer(options =>
    {
        options.ServerInfo = new Implementation
        {
            Name = "acme-projects",
            Version = "1.0.0",
        };
    })
    .WithHttpTransport(options => options.Stateless = true)
    .WithListToolsHandler((request, cancellationToken) =>
        ValueTask.FromResult(new ListToolsResult { Tools = [] }));

WebApplication app = builder.Build();
app.Use(async (context, next) =>
{
    if (context.Request.Host.Host is not ("localhost" or "127.0.0.1"))
    {
        context.Response.StatusCode = StatusCodes.Status421MisdirectedRequest;
        return;
    }
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 && (origin.Count != 1 || origin[0] is not
        ("http://localhost:6274" or "http://127.0.0.1:6274")))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    context.Response.Headers.Vary = "Origin";
    if (origin.Count == 1)
    {
        context.Response.Headers.AccessControlAllowOrigin = origin[0];
        context.Response.Headers.AccessControlExposeHeaders = "Mcp-Session-Id";
    }
    if (HttpMethods.IsOptions(context.Request.Method))
    {
        context.Response.Headers.AccessControlAllowMethods = "GET, POST, DELETE, OPTIONS";
        context.Response.Headers.AccessControlAllowHeaders =
            "Content-Type, Mcp-Session-Id, Mcp-Protocol-Version";
        context.Response.StatusCode = StatusCodes.Status204NoContent;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");

await using (app)
{
    await app.RunAsync();
}
```

```ruby
require "mcp"
require "rackup"
require "rackup/handler/webrick"

server = MCP::Server.new(
  name: "acme-projects",
  version: "1.0.0"
)
transport = MCP::Server::Transports::StreamableHTTPTransport.new(server, stateless: true, enable_json_response: true)
app = Rack::URLMap.new("/mcp" => transport)
Rackup::Handler::WEBrick.run(app, Host: "127.0.0.1", Port: Integer(ENV.fetch("PORT", "3000"))) do |http_server|
  trap("INT") { http_server.shutdown }
  trap("TERM") { http_server.shutdown }
end
```

MCP servers can also return an
[`instructions` field](https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle#initialization)
during initialization. ChatGPT and Codex use these instructions alongside tool
metadata.

Use server instructions for guidance that applies across tools, such as
required tool sequences or shared rate limits. Keep the most important details
in the first 512 characters. Do not repeat every tool description or try to
change the model's personality.

```typescript
const server = new McpServer(
  { name: "acme-projects", version: "1.0.0" },
  {
    instructions:
      "Before updating a project, call get_project to confirm its ID and current status.",
  }
);
```

```python
from mcp.server.fastmcp import FastMCP

server = FastMCP(
    "acme-projects",
    instructions="Before updating a project, call get_project to confirm its ID and current status.",
    port=3000,
    stateless_http=True,
    json_response=True,
)

if __name__ == "__main__":
    server.run(transport="streamable-http")
```

```go
package main

import (
	"context"
	"errors"
	"fmt"
	"github.com/modelcontextprotocol/go-sdk/mcp"
	"log"
	"net"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"
)

func main() {
	ctx, cancel := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer cancel()
	server := mcp.NewServer(&mcp.Implementation{Name: "acme-projects", Version: "1.0.0"}, &mcp.ServerOptions{Instructions: "Before updating a project, call get_project to confirm its ID and current status."})
	handler := mcp.NewStreamableHTTPHandler(func(*http.Request) *mcp.Server { return server }, &mcp.StreamableHTTPOptions{Stateless: true, JSONResponse: true})
	mux := http.NewServeMux()
	mux.Handle("/mcp", handler)
	port := "3000"
	listener, err := net.Listen("tcp", "127.0.0.1:"+port)
	if err != nil {
		log.Fatal(err)
	}
	httpServer := &http.Server{Handler: mux, ReadHeaderTimeout: 5 * time.Second}
	fmt.Println("Listening on http://" + listener.Addr().String())
	shutdownDone := make(chan struct{})
	go func() {
		defer close(shutdownDone)
		<-ctx.Done()
		shutdownCtx, stop := context.WithTimeout(context.Background(), 5*time.Second)
		defer stop()
		if err := httpServer.Shutdown(shutdownCtx); err != nil {
			log.Print(err)
		}
	}()
	if err := httpServer.Serve(listener); err != nil && !errors.Is(err, http.ErrServerClosed) {
		log.Fatal(err)
	}
	<-shutdownDone
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpStatelessSyncServer;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.HttpServletStatelessServerTransport;
import io.modelcontextprotocol.spec.McpSchema;
import java.util.List;
import org.eclipse.jetty.ee10.servlet.ServletContextHandler;
import org.eclipse.jetty.ee10.servlet.ServletHolder;
import org.eclipse.jetty.server.Server;
import org.eclipse.jetty.server.ServerConnector;

public final class AppsSdkMcpCreateTheServerWithInstructions {
  public static McpStatelessSyncServer createServer(HttpServletStatelessServerTransport transport) {
    return McpServer.sync(transport)
        .serverInfo("acme-projects", "1.0.0")
        .capabilities(McpSchema.ServerCapabilities.builder().tools(false).build())
        .instructions(
            "Before updating a project, call get_project to confirm its ID and current status.")
        .build();
  }

  private AppsSdkMcpCreateTheServerWithInstructions() {}

  public static void main(String[] args) throws Exception {
    var mapper = new JacksonMcpJsonMapper(JsonMapper.builder().build());
    var transport =
        HttpServletStatelessServerTransport.builder()
            .jsonMapper(mapper)
            .messageEndpoint("/mcp")
            .securityValidator(
                DefaultServerTransportSecurityValidator.builder()
                    .allowedHosts(List.of("localhost:*", "127.0.0.1:*"))
                    .allowedOrigins(List.of("http://localhost:6274", "http://127.0.0.1:6274"))
                    .build())
            .build();
    var server = createServer(transport);
    var httpServer = new Server();
    var connector = new ServerConnector(httpServer);
    connector.setHost("127.0.0.1");
    connector.setPort(3000);
    httpServer.addConnector(connector);
    var context = new ServletContextHandler();
    context.setContextPath("/");
    context.addServlet(new ServletHolder(transport), "/mcp");
    httpServer.setHandler(context);
    try {
      httpServer.start();
      System.out.println(
          "MCP server listening at http://127.0.0.1:" + connector.getLocalPort() + "/mcp");
      httpServer.join();
    } finally {
      try {
        server.closeGracefully().block();
      } finally {
        httpServer.stop();
      }
    }
  }
}
```

```csharp
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Http;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

// From src/content/platform/dotnet-examples:
// dotnet run -- apps-sdk-mcp-server-create-the-server-2
// MCP endpoint: http://localhost:3000/mcp

WebApplicationBuilder builder = WebApplication.CreateBuilder();
builder.WebHost.UseUrls("http://127.0.0.1:3000");
builder.Logging.ClearProviders();

builder.Services
    .AddMcpServer(options =>
    {
        options.ServerInfo = new Implementation
        {
            Name = "acme-projects",
            Version = "1.0.0",
        };
        options.ServerInstructions = "Before updating a project, call get_project to confirm its ID and current status.";
    })
    .WithHttpTransport(options => options.Stateless = true)
    .WithListToolsHandler((request, cancellationToken) =>
        ValueTask.FromResult(new ListToolsResult { Tools = [] }));

WebApplication app = builder.Build();
app.Use(async (context, next) =>
{
    if (context.Request.Host.Host is not ("localhost" or "127.0.0.1"))
    {
        context.Response.StatusCode = StatusCodes.Status421MisdirectedRequest;
        return;
    }
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 && (origin.Count != 1 || origin[0] is not
        ("http://localhost:6274" or "http://127.0.0.1:6274")))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    context.Response.Headers.Vary = "Origin";
    if (origin.Count == 1)
    {
        context.Response.Headers.AccessControlAllowOrigin = origin[0];
        context.Response.Headers.AccessControlExposeHeaders = "Mcp-Session-Id";
    }
    if (HttpMethods.IsOptions(context.Request.Method))
    {
        context.Response.Headers.AccessControlAllowMethods = "GET, POST, DELETE, OPTIONS";
        context.Response.Headers.AccessControlAllowHeaders =
            "Content-Type, Mcp-Session-Id, Mcp-Protocol-Version";
        context.Response.StatusCode = StatusCodes.Status204NoContent;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");

await using (app)
{
    await app.RunAsync();
}
```

```ruby
require "mcp"
require "rackup"
require "rackup/handler/webrick"

server = MCP::Server.new(
  name: "acme-projects",
  version: "1.0.0",
  instructions: "Before updating a project, call get_project to confirm its ID and current status."
)
transport = MCP::Server::Transports::StreamableHTTPTransport.new(server, stateless: true, enable_json_response: true)
app = Rack::URLMap.new("/mcp" => transport)
Rackup::Handler::WEBrick.run(app, Host: "127.0.0.1", Port: Integer(ENV.fetch("PORT", "3000"))) do |http_server|
  trap("INT") { http_server.shutdown }
  trap("TERM") { http_server.shutdown }
end
```

<a name="section-1756"></a>

#### Define tools from user goals

Create one tool for each distinct action the plugin must support. Prefer
focused operations such as `list_projects`, `get_project`, and
`update_project` over one tool with many unrelated modes.

Each tool needs:

- An action-oriented name and human-readable title.
- A description that explains when to use it.
- An explicit input schema.
- An output schema when the tool returns structured data.
- Accurate safety annotations.
- A handler that authorizes the request and performs the operation.

The model uses this metadata to decide whether and how to call the tool. Treat
names, descriptions, schemas, and annotations as part of the plugin's
user-facing behavior.

```typescript
// Local example data; replace this with your application data.
const projects = [
  { id: "project-1", name: "Website", status: "active" },
  { id: "project-2", name: "Launch", status: "archived" },
];
async function listProjects({ status }: { status?: string }) {
  return projects.filter((project) => !status || project.status === status);
}

import { z } from "zod";

server.registerTool(
  "list_projects",
  {
    title: "List projects",
    description:
      "Use this when the user wants to find or review projects in their Acme workspace.",
    inputSchema: {
      status: z.enum(["active", "archived"]).optional(),
    },
    outputSchema: {
      projects: z.array(
        z.object({
          id: z.string(),
          name: z.string(),
          status: z.string(),
        })
      ),
    },
    annotations: {
      readOnlyHint: true,
      openWorldHint: false,
      destructiveHint: false,
    },
  },
  async ({ status }) => {
    const projects = await listProjects({ status });

    return {
      structuredContent: { projects },
      content: [
        {
          type: "text",
          text: `Found ${projects.length} projects.`,
        },
      ],
    };
  }
);
```

```python
from typing import Annotated, Literal
from pydantic import BaseModel
from mcp.server.fastmcp import FastMCP
from mcp.types import CallToolResult, TextContent, ToolAnnotations

server = FastMCP("docs-example", port=3000, stateless_http=True, json_response=True)


class Project(BaseModel):
    id: str
    name: str
    status: Literal["active", "archived"]


class ProjectsOutput(BaseModel):
    projects: list[Project]


@server.tool(
    title="List projects",
    description="Use this when the user wants to find or review projects in their Acme workspace.",
    annotations=ToolAnnotations(
        readOnlyHint=True, openWorldHint=False, destructiveHint=False
    ),
)
def list_projects(
    status: Literal["active", "archived"] | None = None,
) -> Annotated[CallToolResult, ProjectsOutput]:
    # Local example data; replace with your application's project store.
    projects = [
        {"id": "project-1", "name": "Website", "status": "active"},
        {"id": "project-2", "name": "Launch", "status": "archived"},
    ]
    if status is not None:
        projects = [project for project in projects if project["status"] == status]
    return CallToolResult(
        content=[TextContent(type="text", text=f"Found {len(projects)} projects.")],
        structuredContent={"projects": projects},
    )


if __name__ == "__main__":
    server.run(transport="streamable-http")
```

```go
package main

import (
	"context"
	"errors"
	"fmt"
	"github.com/modelcontextprotocol/go-sdk/mcp"
	"log"
	"net"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"
)

type listProjectsInput struct {
	Status string `json:"status,omitempty"`
}
type project struct {
	ID     string `json:"id"`
	Name   string `json:"name"`
	Status string `json:"status"`
}
type listProjectsOutput struct {
	Projects []project `json:"projects"`
}

func main() {
	ctx, cancel := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer cancel()
	server := mcp.NewServer(&mcp.Implementation{Name: "docs-example", Version: "1.0.0"}, nil)
	closed := false
	mcp.AddTool(server, &mcp.Tool{
		Name:        "list_projects",
		Description: "Use this when the user wants to find or review projects in their Acme workspace.",
		InputSchema: map[string]any{"type": "object", "properties": map[string]any{
			"status": map[string]any{"type": "string", "enum": []string{"active", "archived"}},
		}},
		Annotations: &mcp.ToolAnnotations{ReadOnlyHint: true, OpenWorldHint: &closed, DestructiveHint: &closed},
	}, func(_ context.Context, _ *mcp.CallToolRequest, input listProjectsInput) (*mcp.CallToolResult, listProjectsOutput, error) {
		// Local example data; replace this with your application data.
		projects := []project{{ID: "project-1", Name: "Website", Status: "active"}, {ID: "project-2", Name: "Launch", Status: "archived"}}
		selected := []project{}
		for _, p := range projects {
			if input.Status == "" || input.Status == p.Status {
				selected = append(selected, p)
			}
		}
		result := &mcp.CallToolResult{Content: []mcp.Content{&mcp.TextContent{Text: fmt.Sprintf("Found %d projects.", len(selected))}}}
		return result, listProjectsOutput{Projects: selected}, nil
	})
	handler := mcp.NewStreamableHTTPHandler(func(*http.Request) *mcp.Server { return server }, &mcp.StreamableHTTPOptions{Stateless: true, JSONResponse: true})
	mux := http.NewServeMux()
	mux.Handle("/mcp", handler)
	port := "3000"
	listener, err := net.Listen("tcp", "127.0.0.1:"+port)
	if err != nil {
		log.Fatal(err)
	}
	httpServer := &http.Server{Handler: mux, ReadHeaderTimeout: 5 * time.Second}
	fmt.Println("Listening on http://" + listener.Addr().String())
	shutdownDone := make(chan struct{})
	go func() {
		defer close(shutdownDone)
		<-ctx.Done()
		shutdownCtx, stop := context.WithTimeout(context.Background(), 5*time.Second)
		defer stop()
		if err := httpServer.Shutdown(shutdownCtx); err != nil {
			log.Print(err)
		}
	}()
	if err := httpServer.Serve(listener); err != nil && !errors.Is(err, http.ErrServerClosed) {
		log.Fatal(err)
	}
	<-shutdownDone
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpStatelessSyncServer;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.HttpServletStatelessServerTransport;
import io.modelcontextprotocol.spec.McpSchema;
import java.util.List;
import java.util.Map;
import org.eclipse.jetty.ee10.servlet.ServletContextHandler;
import org.eclipse.jetty.ee10.servlet.ServletHolder;
import org.eclipse.jetty.server.Server;
import org.eclipse.jetty.server.ServerConnector;

public final class AppsSdkMcpDefineToolsFromUserGoals {
  public static McpStatelessSyncServer createServer(HttpServletStatelessServerTransport transport)
      throws Exception {
    var json = JsonMapper.builder().build();
    var mapper = new JacksonMcpJsonMapper(json);
    var tool =
        McpSchema.Tool.builder()
            .name("list_projects")
            .title("List projects")
            .description(
                "Use this when the user wants to find or review projects in their Acme workspace.")
            .inputSchema(
                mapper,
                """
                {
                  "type": "object",
                  "properties": {
                    "status": {"type": "string", "enum": ["active", "archived"]}
                  }
                }
                """)
            .outputSchema(
                mapper,
                """
                {
                  "type": "object",
                  "properties": {
                    "projects": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "id": {"type": "string"},
                          "name": {"type": "string"},
                          "status": {"type": "string"}
                        },
                        "required": ["id", "name", "status"]
                      }
                    }
                  },
                  "required": ["projects"]
                }
                """)
            .annotations(
                json.readValue(
                    """
                    {
                      "readOnlyHint": true,
                      "openWorldHint": false,
                      "destructiveHint": false
                    }
                    """,
                    McpSchema.ToolAnnotations.class))
            .build();
    return McpServer.sync(transport)
        .serverInfo("docs-example", "1.0.0")
        .capabilities(McpSchema.ServerCapabilities.builder().tools(false).build())
        .toolCall(
            tool,
            (exchange, request) -> {
              var arguments = request.arguments();
              Object status = arguments == null ? null : arguments.get("status");
              if (arguments != null
                  && arguments.containsKey("status")
                  && (!(status instanceof String)
                      || !("active".equals(status) || "archived".equals(status)))) {
                return McpSchema.CallToolResult.builder()
                    .isError(true)
                    .addTextContent("status must be active or archived when provided")
                    .build();
              }
              // Local example data; replace this with your application data.
              var projects =
                  List.of(
                      Map.of("id", "project-1", "name", "Website", "status", "active"),
                      Map.of("id", "project-2", "name", "Launch", "status", "archived"));
              var selected =
                  projects.stream()
                      .filter(project -> status == null || status.equals(project.get("status")))
                      .toList();
              return McpSchema.CallToolResult.builder()
                  .isError(false)
                  .addTextContent("Found " + selected.size() + " projects.")
                  .structuredContent(Map.of("projects", selected))
                  .build();
            })
        .build();
  }

  private AppsSdkMcpDefineToolsFromUserGoals() {}

  public static void main(String[] args) throws Exception {
    var mapper = new JacksonMcpJsonMapper(JsonMapper.builder().build());
    var transport =
        HttpServletStatelessServerTransport.builder()
            .jsonMapper(mapper)
            .messageEndpoint("/mcp")
            .securityValidator(
                DefaultServerTransportSecurityValidator.builder()
                    .allowedHosts(List.of("localhost:*", "127.0.0.1:*"))
                    .allowedOrigins(List.of("http://localhost:6274", "http://127.0.0.1:6274"))
                    .build())
            .build();
    var server = createServer(transport);
    var httpServer = new Server();
    var connector = new ServerConnector(httpServer);
    connector.setHost("127.0.0.1");
    connector.setPort(3000);
    httpServer.addConnector(connector);
    var context = new ServletContextHandler();
    context.setContextPath("/");
    context.addServlet(new ServletHolder(transport), "/mcp");
    httpServer.setHandler(context);
    try {
      httpServer.start();
      System.out.println(
          "MCP server listening at http://127.0.0.1:" + connector.getLocalPort() + "/mcp");
      httpServer.join();
    } finally {
      try {
        server.closeGracefully().block();
      } finally {
        httpServer.stop();
      }
    }
  }
}
```

```csharp
using System.Text.Json;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Http;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

// From src/content/platform/dotnet-examples:
// dotnet run -- apps-sdk-mcp-server-define-tools-from-user-goals
// MCP endpoint: http://localhost:3000/mcp

WebApplicationBuilder builder = WebApplication.CreateBuilder();
builder.WebHost.UseUrls("http://127.0.0.1:3000");
builder.Logging.ClearProviders();

builder.Services
    .AddMcpServer(options =>
    {
        options.ServerInfo = new Implementation
        {
            Name = "docs-example",
            Version = "1.0.0",
        };
    })
    .WithHttpTransport(options => options.Stateless = true)
    .WithListToolsHandler((request, cancellationToken) =>
        ValueTask.FromResult(new ListToolsResult
        {
            Tools =
            [
                new Tool
                {
                    Name = "list_projects",
                    Description = "Use this when the user wants to find or review projects in their Acme workspace.",
                    InputSchema = JsonSerializer.SerializeToElement(new
                    {
                        type = "object",
                        properties = new
                        {
                            status = new
                            {
                                type = "string",
                                @enum = new List<string> { "active", "archived" },
                            },
                        },
                    }),
                    Annotations = JsonSerializer.Deserialize<ToolAnnotations>(
                        """
                        {"readOnlyHint":true,"openWorldHint":false,"destructiveHint":false}
                        """)!,
                },
            ],
        }))
    .WithCallToolHandler((request, cancellationToken) =>
    {
        if (request.Params is not { Name: "list_projects" } parameters)
        {
            throw new ArgumentException("Unknown tool.", nameof(request));
        }

        string? status = null;
        if (parameters.Arguments is { } arguments
            && arguments.TryGetValue("status", out JsonElement value))
        {
            if (value.ValueKind != JsonValueKind.String
                || value.GetString() is not ("active" or "archived"))
            {
                return ValueTask.FromResult(new CallToolResult
                {
                    IsError = true,
                    Content = [new TextContentBlock
                    {
                        Text = "status must be active or archived when provided",
                    }],
                });
            }
            status = value.GetString();
        }

        // Local example data; replace this with your application data.
        var projects = new[]
        {
            new { id = "project-1", name = "Website", status = "active" },
            new { id = "project-2", name = "Launch", status = "archived" },
        };
        var selected = projects
            .Where(project => status is null || project.status == status)
            .ToArray();
        return ValueTask.FromResult(new CallToolResult
        {
            Content = [new TextContentBlock
            {
                Text = $"Found {selected.Length} projects.",
            }],
            StructuredContent = JsonSerializer.SerializeToElement(new
            {
                projects = selected,
            }),
        });
    });

WebApplication app = builder.Build();
app.Use(async (context, next) =>
{
    if (context.Request.Host.Host is not ("localhost" or "127.0.0.1"))
    {
        context.Response.StatusCode = StatusCodes.Status421MisdirectedRequest;
        return;
    }
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 && (origin.Count != 1 || origin[0] is not
        ("http://localhost:6274" or "http://127.0.0.1:6274")))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    context.Response.Headers.Vary = "Origin";
    if (origin.Count == 1)
    {
        context.Response.Headers.AccessControlAllowOrigin = origin[0];
        context.Response.Headers.AccessControlExposeHeaders = "Mcp-Session-Id";
    }
    if (HttpMethods.IsOptions(context.Request.Method))
    {
        context.Response.Headers.AccessControlAllowMethods = "GET, POST, DELETE, OPTIONS";
        context.Response.Headers.AccessControlAllowHeaders =
            "Content-Type, Mcp-Session-Id, Mcp-Protocol-Version";
        context.Response.StatusCode = StatusCodes.Status204NoContent;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");

await using (app)
{
    await app.RunAsync();
}
```

```ruby
require "mcp"
require "rackup"
require "rackup/handler/webrick"

class ListProjects < MCP::Tool
  tool_name "list_projects"
  description "Use this when the user wants to find or review projects in their Acme workspace."
  input_schema(
    properties: {
      status: {
        type: "string",
        enum: ["active", "archived"]
      }
    }
  )
  output_schema(
    type: "object",
    properties: {
      projects: {
        type: "array",
        items: {
          type: "object",
          properties: {
            id: { type: "string" },
            name: { type: "string" },
            status: { type: "string" }
          },
          required: ["id", "name", "status"]
        }
      }
    },
    required: ["projects"]
  )
  annotations(read_only_hint: true, open_world_hint: false, destructive_hint: false, idempotent_hint: nil)

  def self.call(server_context:, status: nil)
    # Local example data; replace this with your application data.
    projects = [
      {
        id: "project-1",
        name: "Website",
        status: "active"
      },
      {
        id: "project-2",
        name: "Launch",
        status: "archived"
      }
    ].select { |project| status.nil? || project[:status] == status }
    MCP::Tool::Response.new(
      [
        {
          type: "text",
          text: "Found #{projects.length} projects."
        }
      ],
      structured_content: { projects: projects }
    )
  end
end

server = MCP::Server.new(name: "docs-example", version: "1.0.0", tools: [ListProjects])
transport = MCP::Server::Transports::StreamableHTTPTransport.new(server, stateless: true, enable_json_response: true)
app = Rack::URLMap.new("/mcp" => transport)
Rackup::Handler::WEBrick.run(app, Host: "127.0.0.1", Port: Integer(ENV.fetch("PORT", "3000"))) do |http_server|
  trap("INT") { http_server.shutdown }
  trap("TERM") { http_server.shutdown }
end
```

<a name="section-1757"></a>

#### Return useful results without UI

A tool result can include:

- `structuredContent`: concise data the model can inspect and use in later
  calls.
- `content`: text or other MCP content that helps the model answer the user.
- `_meta`: client-specific data hidden from the model.

Return enough information for the model to complete the workflow without a
component. Use stable identifiers in structured results so later tools can
refer to the same records.

Do not put secrets, access tokens, or unnecessary personal data in tool
results. Treat `_meta` as hidden from the model, not as a substitute for
authorization or secure storage.

<a name="section-1758"></a>

#### Authenticate and authorize requests

Add authentication when a tool reads private data or takes action for a user.
Enforce authorization in the MCP server for every request; never rely on the
model to decide whether a user has access.

See [Authenticate users](https://developers.openai.com/plugins/build/auth) for OAuth discovery, security
schemes, and authorization challenges.

To improve the experience of using multiple accounts, expose an authenticated,
read-only profile tool and mark it with `_meta["openai/profile"]: true`.
OpenAI uses the profile information to identify connected accounts consistently
and help users tell them apart. Resolve the profile from the request's validated
credentials, and keep every tool call scoped to those credentials. Users can
connect multiple accounts without a profile tool. See
[Support multiple accounts](https://developers.openai.com/plugins/build/auth#support-multiple-accounts) for
the schema and implementation example.

<a name="section-1759"></a>

#### Tool annotations and elicitation

Set annotations according to actual behavior:

- `readOnlyHint`: `true` only when the tool cannot change state.
- `destructiveHint`: `true` when a tool can cause irreversible or difficult to
  reverse outcomes.
- `openWorldHint`: `true` when a tool accesses the public internet or open-ended
  external entities, including through read-only actions such as web search.
  A tool limited to a bounded private account or workspace can set this to
  `false`, even when that service is externally hosted.

Annotations help ChatGPT and Codex choose appropriate confirmation and safety
behavior. They do not replace authorization, validation, or confirmation in
your server.

Use MCP elicitation when the server needs structured information that was not
provided in the original tool call. Keep elicitation focused on information
the user can reasonably supply. Do not use it to collect secrets or bypass
normal authentication.

<a name="section-1760"></a>

#### Company knowledge compatibility

Company knowledge can use read-only tools from your MCP server. To make a
plugin eligible as a company knowledge source, implement the standard
`search` and `fetch` tool input schemas and mark other read-only tools with
`readOnlyHint: true`.

Return absolute, user-openable URLs for sources that the model should cite. Keep
internal document identifiers in the result's `id` field. For the required
schemas and result shapes, see
[Building MCP servers for ChatGPT and API integrations](https://platform.openai.com/docs/mcp).

<a name="section-1761"></a>

#### Run and test locally

Expose a streamable HTTP endpoint, typically at `/mcp`, then inspect it with
[MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector):

```bash
npx @modelcontextprotocol/inspector
```

In the Inspector UI, select **Streamable HTTP** and enter
`http://localhost:3000/mcp`.

Use the inspector to:

1. Confirm that initialization succeeds.
2. Review server instructions and the advertised tool list.
3. Call every tool with representative and invalid inputs.
4. Verify schemas, results, errors, and annotations.
5. Confirm that authorization is enforced for private data and write actions.

Then [connect the custom MCP server to ChatGPT](https://developers.openai.com/plugins/deploy/connect-chatgpt) and run the direct,
indirect, edge-case, and out-of-scope requests from your use-case inventory.

<a name="section-1762"></a>

#### Deploy the endpoint

For public plugin submission, deploy the MCP server at a stable, publicly
reachable HTTPS endpoint. [Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)
can connect a private MCP server in ChatGPT, but it does not satisfy
public submission requirements.

The production endpoint must:

- Support the MCP streamable HTTP transport.
- Respond at a stable URL, typically ending in `/mcp`.
- Meet the latency and availability needs of the plugin's workflows.
- Reach required services and data stores.
- Preserve authentication and authorization boundaries.
- Produce logs and metrics for failed initialization and tool calls.

If the MCP server must remain private, deploy a public HTTPS proxy that forwards
MCP requests to the private server. Use
[OpenAI-managed mTLS](https://developers.openai.com/plugins/build/auth#mutual-tls-mtls) to authenticate
ChatGPT as the MCP client, and use [OAuth 2.1](https://developers.openai.com/plugins/build/auth) when your
plugin requires user authentication. If your network requires an IP allowlist,
use the published [ChatGPT connectors IP ranges](https://developers.openai.com/api/docs/guides/ip-addresses)
and update the allowlist automatically. An IP allowlist does not replace
authentication or authorization.

The public endpoint must remain reachable for plugin review and
[domain verification](https://developers.openai.com/plugins/deploy/submission#domain-verification). Do not
use Secure MCP Tunnel alone, a temporary tunnel, or a local endpoint for public
submission.

<a name="section-1763"></a>

#### Choose infrastructure

You can deploy the MCP server to serverless, container, edge, or traditional
application infrastructure. Choose a platform based on:

- Runtime and dependency support.
- Streaming response behavior.
- Cold-start and request latency.
- Network access to required services.
- Data residency and compliance requirements.
- Secret management.
- Logging, tracing, and alerting.
- Rollback and versioning support.

If the server also hosts optional UI assets, deploy those assets at stable
origins allowed by the component's
[content security policy](https://developers.openai.com/plugins/build/chatgpt-ui#content-security-policy-csp).

<a name="section-1764"></a>

#### Configure the production endpoint

Before deployment:

1. Set production credentials through the host's secret-management system.
2. Configure the authorization server and allowed redirect behavior.
3. Apply timeouts and rate limits to expensive or externally visible tools.
4. Remove debug responses and unnecessary personal data.
5. Confirm that logs do not contain access tokens or sensitive tool results.

After deployment, call the production endpoint with
[MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector). Verify
initialization, server instructions, tools, schemas, annotations,
authentication, results, and errors.

<a name="section-1765"></a>

#### Plan for updates

Keep published tool names and schemas backward compatible. Add fields or tools
without breaking existing contracts. If metadata changes, refresh the
custom MCP server connection and rerun the evaluation set before submission.

For optional UI, version resource identifiers when HTML, JavaScript, or CSS
changes in a way that could break a cached component.

<a name="section-1766"></a>

#### Add MCP extensions

OpenAI MCP Extensions connect your plugin to ChatGPT's sidebar, composer, and
file viewers. See [Plugin Extensions](https://developers.openai.com/plugins/build/extensions) for examples
and setup.

<a name="section-1767"></a>

#### Security reminders

- Treat every tool input as untrusted.
- Validate parameters and enforce authorization on the server.
- Require confirmation for consequential write actions.
- Keep secrets and sensitive data out of tool metadata and results.
- Log enough context to investigate failures without logging credentials or
  unnecessary personal data.
- Rate-limit expensive or externally visible actions.

<a name="section-1768"></a>

### Build skills

Source: [Build skills](build-skills.md)

Use agent skills to extend ChatGPT and Codex with task-specific capabilities. A
skill packages instructions, resources, and optional scripts so either product
can follow a workflow reliably. Skills build on the
[open agent skills standard](https://agentskills.io).

Skills are the authoring format for reusable workflows. Plugins distribute
reusable skills and connectors through the universal plugin directory shared
by ChatGPT and Codex. Plugins are available in ChatGPT on the web,
desktop, and mobile, in Codex in the ChatGPT desktop app, and through Codex
CLI. Use skills to design the workflow itself, then package it as a
[plugin](https://developers.openai.com/plugins/build/plugins) when you want
other people to install it.

Standalone skills are available in the ChatGPT desktop app, Codex CLI, and IDE
extension. Skills bundled in plugins are also available in ChatGPT on the web, desktop, and mobile.

In the ChatGPT desktop app, open **Skills** in the sidebar to view and explore skills
created across your projects.

Skills use **progressive disclosure**. ChatGPT and Codex start with a list of
available skills and read the full `SKILL.md` instructions when they select one.

Starting in version 0.176.0, Codex CLI omits skill descriptions from the
model's initial skill list by default. [More
details](#skill-descriptions-in-codex-cli)

A skill is a directory with a `SKILL.md` file plus optional scripts and references. The `SKILL.md` file must include `name` and `description`.

<a name="section-1769"></a>

#### How ChatGPT and Codex use skills

ChatGPT and Codex can activate skills in two ways:

1. **Explicit invocation:** Include the skill directly in your prompt. In
   ChatGPT, type `@` to select a skill. In Codex CLI or the IDE extension, run
   `/skills` or type `$` to mention a skill.
2. **Implicit invocation:** By default, the model can select a skill when
   its `name` matches your task.

<a name="section-1770"></a>

#### Skill descriptions in Codex CLI

Codex CLI 0.175.0 included each skill's name, location, and description in
the model's initial list by default. Starting in 0.176.0, the default list
includes only names and locations. The goal is to keep the initial prompt
short and prevent unrelated descriptions from triggering a skill.

If the task appears only in a skill's description, mention the skill
explicitly or give it a name that describes the task. For example, if
`release` writes release notes, rename it `write-release-notes`.

Keep the required `description` concise. Explain when to use the skill and
when to skip it. The CLI skill picker shows this text if the skill has no
short description.

To include descriptions in the initial list again, set
`omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml`
and restart Codex.

<a name="section-1771"></a>

#### Context budget for the initial skill list

By default, Codex uses up to 2% of the model's context window for all skill
names and locations combined. If you include descriptions, they count toward
the same limit. If the context window size is unknown, the limit is 8,000
characters. To set a custom limit of up to 10,000 tokens, use
[`skills.max_context_tokens`](config-file/config-reference.md).

If the list exceeds the limit, Codex shortens any descriptions first. If the
list still doesn't fit, Codex omits some skills and shows a warning. The
limit doesn't apply to the `SKILL.md` instructions Codex reads after selecting
a skill.

<a name="section-1772"></a>

#### Create a skill

If you already know the workflow and it's easier to show than describe, use
[Record & Replay](extend/record-and-replay.md). The recorder captures the
workflow, inspects the steps, and drafts a reusable skill from the
demonstration.

If you want to describe the skill instead, use the built-in creator. In ChatGPT, invoke it as `@skill-creator`. In Codex, invoke it as:

```text
$skill-creator
```

The creator asks what the skill does, when it should trigger, and whether it should stay instruction-only or include scripts. Instruction-only is the default.

You can also create a skill manually by creating a folder with a `SKILL.md` file:

```md
---
name: skill-name
description: Explain exactly when this skill should and should not trigger.
---

Skill instructions for ChatGPT or Codex to follow.
```

Codex detects skill changes automatically. If an update doesn't appear, restart Codex.

<a name="section-1773"></a>

#### Where Codex loads local skills

Codex reads skills from repository, user, admin, and system locations. For repositories, Codex scans `.agents/skills` in every directory from your current working directory up to the repository root. If two skills share the same `name`, Codex doesn't merge them; both can appear in skill selectors.

| Skill Scope                                                                    | Location                                                                                                                                                                                             | Suggested use                                                       |
| :----------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------ |
| `REPO`                                                                         | `$CWD/.agents/skills`                                                                                                                                                                                |
| Current working directory: where you launch Codex.                             | If you're in a repository or code environment, teams can check in skills relevant to a working folder. For example, skills only relevant to a microservice or a module.                              |
| `REPO`                                                                         | `$CWD/../.agents/skills`                                                                                                                                                                             |
| A folder above CWD when you launch Codex inside a Git repository.              | If you're in a repository with nested folders, organizations can check in skills relevant to a shared area in a parent folder.                                                                       |
| `REPO`                                                                         | `$REPO_ROOT/.agents/skills`                                                                                                                                                                          |
| The topmost root folder when you launch Codex inside a Git repository.         | If you're in a repository with nested folders, organizations can check in skills relevant to everyone using the repository. These serve as root skills available to any subfolder in the repository. |
| `USER`                                                                         | `$HOME/.agents/skills`                                                                                                                                                                               |
| Any skills checked into the user's personal folder.                            | Use to curate skills relevant to a user that apply to any repository the user may work in.                                                                                                           |
| `ADMIN`                                                                        | `/etc/codex/skills`                                                                                                                                                                                  |
| Any skills checked into the machine or container in a shared, system location. | Use for SDK scripts, automation, and for checking in default admin skills available to each user on the machine.                                                                                     |
| `SYSTEM`                                                                       | Bundled with Codex by OpenAI.                                                                                                                                                                        | Includes `skill-creator` and `skill-installer`. Enabled by default. |

Codex supports symlinked skill folders and follows the symlink target when scanning these locations.

These locations are for authoring and local discovery. When you want to
distribute reusable skills beyond a single repo, or optionally bundle them with
connectors, use [plugins](https://developers.openai.com/plugins/build/plugins).

<a name="section-1774"></a>

#### Distribute skills with plugins

Direct skill folders are best for local authoring and repo-scoped workflows. If
you want to distribute a reusable skill, bundle two or more skills together, or
ship a skill alongside a connector, package them as a
[plugin](https://developers.openai.com/plugins/build/plugins).

Plugins can include one or more skills. They can also optionally bundle
registered MCP server connections, bundled MCP server configuration, and
presentation assets in a single package.

<a name="section-1775"></a>

#### Install curated skills for local use

To add curated skills beyond the built-ins for your own local Codex setup, use `$skill-installer`. For example, to install the `$linear` skill:

```bash
$skill-installer linear
```

You can also prompt the installer to download skills from other repositories.
Codex detects newly installed skills automatically; if one doesn't appear,
restart Codex.

Use this for local setup and experimentation. For reusable distribution of your
own skills, prefer plugins.

<a name="section-1776"></a>

#### Enable or disable local Codex skills

Use `[[skills.config]]` entries in `~/.codex/config.toml` to disable a skill without deleting it:

```toml
[[skills.config]]
path = "/path/to/skill/SKILL.md"
enabled = false
```

Use exactly one selector per entry. An absolute `path` matches one
`SKILL.md` file. A `name` matches every skill with that name. When more than
one entry matches a skill, the last matching entry wins.

To turn off all bundled system skills for the current project, add this setting
to its trusted `.codex/config.toml`:

```toml
[skills.bundled]
enabled = false
```

Restart Codex after changing the configuration.

<a name="section-1777"></a>

#### Optional metadata

Add `agents/openai.yaml` to configure UI metadata in the [ChatGPT desktop app](app.md), to set invocation policy, and to declare tool dependencies for a more seamless experience with using the skill.

```yaml
interface:
  display_name: "Optional user-facing name"
  short_description: "Optional user-facing description"
  icon_small: "./assets/small-logo.svg"
  icon_large: "./assets/large-logo.png"
  brand_color: "#3B82F6"
  default_prompt: "Optional surrounding prompt to use the skill with"

policy:
  allow_implicit_invocation: false

dependencies:
  tools:
    - type: "mcp"
      value: "openaiDeveloperDocs"
      description: "OpenAI Docs MCP server"
      transport: "streamable_http"
      url: "https://developers.openai.com/mcp"
```

`allow_implicit_invocation` (default: `true`): When `false`, Codex won't implicitly invoke the skill based on user prompt; explicit `$skill` invocation still works.

<a name="section-1778"></a>

#### Best practices

- Keep each skill focused on one job.
- Prefer instructions over scripts unless you need deterministic behavior or external tooling.
- Write imperative steps with explicit inputs and outputs.
- Test prompts that should select the skill and similar prompts that should skip it.

For more examples, see
[GitHub CI repair](https://github.com/openai/skills/tree/main/skills/.curated/gh-fix-ci),
[PDF](https://github.com/openai/skills/tree/main/skills/.curated/pdf),
[Linear](https://github.com/openai/skills/tree/main/skills/.curated/linear),
[openai/skills](https://github.com/openai/skills), and the
[agent skills specification](https://agentskills.io/specification). For
installable distribution, prefer [plugins](https://developers.openai.com/plugins/build/plugins).

<a name="section-1779"></a>

### Build skills

Source: [Build skills](https://developers.openai.com/plugins/build/skills.md)

A skill complements your MCP server by teaching ChatGPT and Codex how to use
its tools in a repeatable workflow. Use the server for live data,
authentication, authorization, and controlled actions. Use the skill for tool
sequences, decision points, output requirements, examples, templates, and
other reusable guidance.

A plugin can contain one skill or a group of related skills. Keep every skill
focused on a recognizable user goal from your
[use-case inventory](https://developers.openai.com/plugins/plan/use-case). A skill can also work without an
MCP server when the workflow needs only packaged instructions and resources.

<a name="section-1780"></a>

#### Create a skill

The fastest way to start is with the built-in skill creator. Describe the user
goal and the MCP tools that support it:

```text
@skill-creator Create a skill named tabletop-dice that understands dice
notation such as 3d6, calls roll_dice once for each die, and reports every
roll and the total.
```

In Codex, invoke the same creator as `$skill-creator`.

You can also create the files manually. Each skill lives in its own directory
and requires a `SKILL.md` file:

<a name="section-1781"></a>

#### Write `SKILL.md`

Start the file with a name and a description, followed by the instructions:

```md
---
name: tabletop-dice
description: Roll one or more dice for tabletop games and report each result and the total.
---

Use this skill when the user asks to roll dice.

1. Parse requests written as `NdS` as N dice with S sides. For example, `3d6`
   means three six-sided dice.
2. Call `roll_dice` once for each requested die and pass S as `sides`.
3. Report each tool result in order.
4. When the user requests multiple dice, add the results and report the total.

Do not invent, replace, or reroll a result unless the user asks you to.
```

The description determines when the model considers the skill. State the
workflow and the conditions that should trigger it. Put detailed procedure,
format, and safety instructions in the body.

<a name="section-1782"></a>

#### Define the workflow boundary

Connect every skill to one or more use cases. The instructions should make the
following clear:

- What input the workflow expects.
- Which steps the model should follow.
- What output the user should receive.
- Which facts the model must not infer.
- When the workflow should ask a question, stop, or decline.
- Which supporting files the model should consult.

Prefer one focused skill over a large collection of loosely related
instructions. Split workflows when they have different triggers, inputs, or
success criteria.

<a name="section-1783"></a>

#### Review instruction following

When writing or importing skills for GPT-6 Astra, review the [instruction-following guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6-astra#gpt-6-astra-instruction-following).
Audit skills and supporting files for unclear or conflicting instructions, and
make the priority of explicit user instructions over skill guidelines clear.

<a name="section-1784"></a>

#### Add supporting resources

Keep `SKILL.md` concise and place detailed material next to it:

- Use `references/` for policies, schemas, examples, and background material.
- Use `assets/` for templates or files the workflow should copy or transform.
- Use `scripts/` when the workflow needs deterministic computation or file
  processing.

Reference supporting files from `SKILL.md` and explain when to load or run
them. Do not add a script when instructions and existing tools can complete the
task reliably.

<a name="section-1785"></a>

#### Connect skills to MCP tools

A skill can guide the model through tools exposed by the plugin's MCP server.
Use the skill for workflow instructions and the server for live data,
authorization, and controlled actions.

If a skill requires an MCP server, declare the dependency in
`agents/openai.yaml`:

```yaml
dependencies:
  tools:
    - type: "mcp"
      value: "dice-roller"
      description: "Roll an N-sided die"
      transport: "streamable_http"
      url: "https://tinymcp.dev/api/moldy-aloof-zettabyte/mcp"
```

A dependency makes the required tool available; it does not replace clear
workflow instructions. Tell the model which tools to use, in what order, and
how to handle missing or ambiguous results.

<a name="section-1786"></a>

#### Test the skill

Test with representative requests from the use-case inventory:

1. Direct requests that should activate the skill.
2. Indirect requests that express the same goal.
3. Incomplete inputs that should trigger a follow-up question.
4. Requests that should not activate the skill.
5. Edge cases where the skill must avoid inventing information or taking an
   unsupported action.

Review both activation and output quality. Refine the description when the
skill activates at the wrong time. Refine the instructions when it chooses the
right workflow but produces an inconsistent result.

<a name="section-1787"></a>

#### Package the skill

Point the plugin manifest at the skills directory:

```json
{
  "name": "dice-roller",
  "version": "1.0.0",
  "description": "Roll dice for tabletop games",
  "skills": "./skills/",
  "apps": "./.app.json"
}
```

See [Package your plugin](https://developers.openai.com/plugins/build/plugins) for the complete manifest,
MCP server mapping, local testing, and distribution flow.

<a name="section-1788"></a>

### Computer History

Source: [Computer History](customization/computer-history.md)

Computer History is **off by default** for ChatGPT Pro, Business, and
Enterprise users in the ChatGPT desktop app on macOS. Pro users can choose to
turn it on. For Business and Enterprise workspaces, an administrator must
explicitly grant access before each member can choose to turn it on. Computer
History also requires [Memories](customization/memories.md) and is not
available with an API key or Amazon Bedrock. It's available in supported
regions, including the European Economic Area (EEA), Switzerland, and the
United Kingdom.

Computer History turns your activity across apps and websites into memories and
a timeline that ChatGPT and Codex can reference. You can ask natural questions
about recent work, pick up where you left off, understand patterns in how you
work, and turn repeated workflows into skills or automations.

Your history starts only after you choose to turn it on. You control which apps
and websites contribute, can see and pause collection from the macOS menu bar,
and can inspect or delete your history at any time.

Computer History replaces the earlier Chronicle research preview, but it is a
rebuilt system rather than a rename. It uses interaction events, along with
text and other context available through macOS accessibility features, to
create summaries you can review and delete. It does not include screenshots in
your history or record audio, and private-mode web browsing activity is never
included.

<a name="section-1789"></a>

#### How Computer History helps

Computer History supplies recent activity as context. When a file, Slack
conversation, Google Doc, or another source is better for the task, ChatGPT and
Codex can use the history to identify that source and then read it directly.

<a name="section-1790"></a>

#### Pick up where you left off

Ask what you were doing before a break without reconstructing every open app,
document, and next step.

<a name="section-1791"></a>

#### Find recent work

Refer to a document, conversation, or task the way you remember it. Computer
History can use the activity timeline to identify the source you mean.

<a name="section-1792"></a>

#### Reuse workflows

When Computer History notices repeatable work, a timeline entry can suggest a
skill or automation. Review the suggestion, then ask Codex to create it from the
recorded workflow.

<a name="section-1793"></a>

#### How Computer History works

Computer History creates an interaction-event stream from allowed apps and
websites. Events can include clicks, typing, keyboard shortcuts, app switches,
and context that macOS exposes through its accessibility system. Computer
History periodically turns these events into text summaries and local memory
files.

Computer History does not include screenshots in your history or record
microphone input or system audio. Private-mode web browsing activity is never
included.

In **Settings > Computer history > History**, the timeline groups summaries by
day and time. Each item can show:

- A title and text summary of the activity.
- The apps that contributed to the summary.
- A suggested skill or automation when ChatGPT identifies repeatable work.
- Actions to reveal the memory file in Finder or delete the item.

Select **Ask about your history** to start a chat with Computer History, or use
prompts such as:

- “What was I working on before my last break?”
- “Where can I find the proposal document I was looking for earlier today?”
- “Give me a list of tasks I’ve worked on today and their status.”
- “Prepare a summary of what I did yesterday for standup.”

<a name="section-1794"></a>

#### Permissions and access

Computer History uses separate controls for workspace access, personal opt-in,
memories, and the apps or websites included in your history:

- **Workspace access:** Computer History is off by default in Business and
  Enterprise workspaces and is unavailable until an administrator
  explicitly grants access. Enterprise administrators can use **Enable Computer
  History** in [**Workspace Settings > Permissions & roles**](https://chatgpt.com/admin/settings)
  to grant access to the appropriate workspace roles.
- **Personal opt-in:** Granting workspace access only lets a member choose to
  turn on Computer History. It does not turn on the feature for anyone. Each
  person must opt in individually, including ChatGPT Pro users.
- **Memories:** Computer History also requires [Memories](customization/memories.md).
  Use `/memories` to control whether an individual chat can use local memories
  or contribute to future memories.
- **Apps and websites:** Your app and website permissions determine which
  sources can contribute interaction events. You can allow only specific
  sources or exclude apps and website URLs you do not want included.

If your workspace role does not have access, changing local settings cannot
enable Computer History.

<a name="section-1795"></a>

#### Turn on Computer History

Computer History is off by default. If you use a Business or Enterprise
workspace, ask your administrator to grant you access before turning it on.
Administrator approval does not opt you in.

1. Open the ChatGPT desktop app on macOS.
2. In Settings, under **Integrations**, select **Computer history**.
3. Select **Turn on** and review the privacy, permissions, and local-storage
   information.
4. If prompted, turn on **Memories**. Computer History requires Memories so it
   can use activity context across chats and tasks.
5. Choose which apps and websites can contribute to your history, then follow
   any macOS permission prompts.

Computer History does not require Screen Recording permission. If the setting
does not appear, confirm that your plan supports Computer History and that your
workspace administrator has enabled it, if applicable.

<a name="section-1796"></a>

#### Control what is included

You control which apps and websites contribute to future history and whether
Computer History is actively collecting interaction events.

<a name="section-1797"></a>

#### Choose apps and websites

Under **Settings > Computer history > Permissions**, choose which apps and
websites Computer History can include:

- **Exclude these apps** and **Exclude these websites** block the apps or URLs
  you specify while allowing other supported sources.
- **Include only these apps** and **Include only these websites** allow only the
  sources you explicitly choose.

You can also select an app icon in a history timeline item to exclude that app
from future history. You can include it again later.

Private-mode web browsing activity is never included. Changing app or website
permissions affects future history. To remove existing items, delete or clear
them.

<a name="section-1798"></a>

#### Pause, resume, or stop collection

Use the Computer History settings or macOS menu bar to control when the feature
collects activity:

- Select the ChatGPT icon in the macOS menu bar and expand the Computer History
  menu to see what activity it captures and access its controls.
- Select **Pause** to stop collecting new interaction events, or select
  **Resume** when you are ready to start again.
- Turn off Computer History to stop future activity collection.

Computer History can include interaction events from communication apps and
websites. Turn it off during communications with other people unless you have
their prior express consent. Consider pausing it or excluding apps that contain
sensitive health, financial, or personal information.

When you pause Computer History, no new interaction events will be collected, but
an in-flight summary of previous events may still continue until it's finished.

<a name="section-1799"></a>

#### Review and clear history

Open **Settings > Computer history > History** to inspect what Computer History
has summarized. You can reveal a summary’s local memory file in Finder, delete
an individual timeline item, or clear the last 10 minutes, last hour, last day,
or all history. The macOS menu bar also lets you clear the last session for a
recent app.

Clearing history deletes the relevant interaction events and any memories
created from them. This cannot be undone.

<a name="section-1800"></a>

#### Privacy and local storage

Computer History stores the interaction-event stream temporarily on your Mac so
ChatGPT and Codex can generate memories and build suggested workflows. The
stream can include activity such as clicks and typing, along with text and other
context available through macOS accessibility features. Computer History does
not include screenshots in your history or record microphone input or system
audio. Private-mode web browsing activity is never included.

Temporary event files are retained for up to 48 hours. Generated memory files
remain on your filesystem until you delete or clear them, and you can reveal
those files from the History timeline.

<a name="section-1801"></a>

#### Where does Computer History store my data?

Computer History saves interaction events temporarily on your Mac. The event
files are isolated within the ChatGPT
[App Group](https://developer.apple.com/documentation/xcode/protecting-local-app-data-using-containers),
which prevents other apps from accessing them without explicit permission.
ChatGPT and Codex delete these event files after 48 hours.

Computer History generates the same kind of local memories as Codex: plain-text
Markdown files that you can read and modify. Those files are stored
under `$CODEX_HOME/memories/extensions/skysight/`, which typically resolves to
`~/.codex/memories/extensions/skysight/`.

<a name="section-1802"></a>

#### What data gets shared with OpenAI?

Computer History captures interaction events locally, then periodically starts
an ephemeral Codex session with access to the interaction-event stream to
summarize your activity into memories.

OpenAI processes temporary event files on its servers to generate memories,
which are then stored locally on your Mac. OpenAI does not retain those event
files after processing unless required by law and does not use them for
training.

When ChatGPT or Codex uses a memory in a future chat, relevant memory contents
and interaction events may be included as context. This chat content may be
used to improve OpenAI models if allowed by your
[ChatGPT data controls](https://help.openai.com/en/articles/7730893-data-controls-faq).
Memories also follow the same
[chat-level controls as other Codex memories](customization/memories.md#control-memories-per-chat).

<a name="section-1803"></a>

#### Prompt injection risk

Computer History increases the risk of prompt injection from content in apps
and websites. For example, if you visit a website containing malicious
instructions, ChatGPT or Codex might follow those instructions.

<a name="section-1804"></a>

#### Token usage

Computer History uses tokens while it summarizes activity and creates memories.

<a name="section-1805"></a>

#### Troubleshooting

If Computer History is available but does not start:

1. Confirm that **Memories** is on.
2. Open **Settings > Computer history** and select **Finish setup**, **Resume**,
   or **Try again**, depending on the status shown.
3. Quit and reopen the ChatGPT desktop app if the setting remains unavailable.

<a name="section-1806"></a>

### Connect and test your plugin

Source: [Connect and test your plugin](https://developers.openai.com/plugins/deploy/connect-chatgpt.md)

Test each capability before testing the complete installed plugin. If the
plugin includes an MCP server, start by connecting and evaluating the server in
ChatGPT. Then package the plugin with its skills and test the complete
experience. Skills-only plugins can skip the first section.

Keep your evaluation prompts and results throughout development so you can
compare behavior across releases.

<a name="section-1807"></a>

#### Test an MCP server (optional)

<a name="section-1808"></a>

#### Prepare the endpoint

Confirm that:

- The MCP server is reachable through a public HTTPS endpoint or
  [Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels).
- A public endpoint supports streamable HTTP, typically at `/mcp`, or the
  tunnel can reach its configured stdio or HTTP MCP server.
- Tool names, descriptions, schemas, and annotations are present.
- Authentication discovery works for tools that require an account.

Use Secure MCP Tunnel to connect a private MCP server in ChatGPT without
exposing the server to the public internet. A development tunnel or another
HTTPS forwarding service can also provide an endpoint for local testing. These
testing options do not replace the public HTTPS endpoint required for
[plugin submission](https://developers.openai.com/plugins/build/mcp-server#deploy-the-endpoint).

<a name="section-1809"></a>

#### Inspect the MCP server

Use [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) to
list and call tools directly:

```bash
npx @modelcontextprotocol/inspector@latest
```

Exercise each tool with representative inputs, edge cases, missing identifiers,
and empty results. Verify schema validation, authentication errors, annotations,
confirmation behavior, and the model-readable result.

<a name="section-1810"></a>

#### Add the MCP server

Account and workspace policies apply to adding and using custom MCP servers.

1. Go to [ChatGPT Plugins](https://chatgpt.com/plugins).
2. Select the plus button, then **Add custom MCP server**.
3. Enter a user-facing name and description.
4. Under **Connection**, choose the connection method:
   - For a public endpoint, enter the MCP server URL, including the `/mcp` path.
   - For Secure MCP Tunnel, select **Tunnel**, then choose an available tunnel
     or enter its `tunnel_id`.
5. Configure authentication, review the risk warning, and select **I understand and want to continue**.
6. Select **Create as a plugin**.
7. Review the tools and metadata discovered from the server.

If ChatGPT cannot connect, verify the public HTTPS endpoint with MCP Inspector,
or check the tunnel's workspace association and `tunnel-client` status. Resolve
transport, initialization, schema, or authentication errors before continuing.

<a name="section-1811"></a>

#### Check tool selection

Install the resulting plugin, then start a new conversation. Type `@` in the
prompt box and select the plugin. Create
an evaluation set that includes:

- Direct requests that should call a specific tool.
- Indirect requests that express the same goal.
- Follow-up requests that reuse identifiers from earlier results.
- Write actions that require authorization or confirmation.
- Unsupported requests that shouldn't call a tool.

For each request, record the selected tool, arguments, result, errors, and
confirmation behavior. Rerun the set whenever you change tool names,
descriptions, schemas, or annotations.

If the server returns optional UI, test both the component and the
model-readable result.

<a name="section-1812"></a>

#### Test through the API Playground

For raw request and response logs, open the
[API Playground](https://platform.openai.com/playground):

1. Choose **Tools → Add → MCP Server**.
2. Enter the HTTPS endpoint and connect.
3. Run test prompts and inspect the request and response data.

<a name="section-1813"></a>

#### Refresh metadata

After changing tool names, descriptions, schemas, annotations, authentication,
or UI resources:

1. Deploy or restart the MCP server.
2. Open the connection at [ChatGPT Plugins](https://chatgpt.com/plugins).
3. Select **Refresh**.
4. Confirm that the advertised metadata changed.
5. Start a new conversation and rerun the affected tests.

This refresh flow applies to custom MCP servers connected directly in ChatGPT.
Published plugins use
[continuous review](https://developers.openai.com/plugins/deploy/app-review#continuous-review-and-tool-updates)
for tool updates. Changes to submitted plugin information or imported skills
still require a new version, review, and publication.

Before packaging the plugin, confirm that:

- The tool list matches the documented capabilities.
- Structured results match each tool's declared output schema.
- Authentication failures return useful errors.
- Positive prompts select the expected tools and negative prompts don't.
- Optional UI renders without console errors and restores state correctly.

<a name="section-1814"></a>

#### Test the complete plugin

After the MCP server works—or immediately for a skills-only plugin—package and
install the complete plugin from a local source:

1. [Package the plugin](https://developers.openai.com/plugins/build/plugins) with its skills, manifest, and
   MCP server connection when applicable.
2. Add the plugin to a local marketplace and install it from the Plugins
   Directory.
3. Start a new conversation with the plugin enabled.
4. Run representative requests from the plugin's use-case inventory.

Create an evaluation set that includes:

- Direct requests that should use a skill.
- Indirect requests that express the same goal.
- Follow-up requests that depend on an earlier result.
- Negative requests that shouldn't use the plugin.
- Boundary cases that the plugin intentionally doesn't support.

For each request, check that the plugin follows the skill instructions, uses
the expected resources, completes every required step, and produces a useful
result. Record any missing steps, unnecessary activations, or inconsistent
results.

For plugins with an MCP server, also confirm that skills invoke the right tools,
tool results return to the workflow, authentication works after installation,
and users can complete each combined workflow from start to finish.

Before submission, confirm that:

- Each skill activates for the intended requests.
- Similar phrasing produces consistent behavior.
- Unsupported requests don't activate the plugin.
- Bundled files and references resolve after installation.
- The plugin's starter prompts represent workflows it can complete.
- For plugins with an MCP server, bundled skills and tools work together as
  intended.

<a name="section-1815"></a>

### Custom Code Review rules for Codex

Source: [Custom Code Review rules for Codex](https://developers.openai.com/blog/custom-code-review-rules-for-codex.md)

When doing code reviews with Codex, some comments keep coming back. It could be about preserving an older API contract, keeping customer data out of logs, or avoiding a rename that would break another service. These checks are important, but they are easy to miss when the context lives with a handful of reviewers.

Codex Code Review can now use custom repository rules in `AGENTS.md` to catch those issues and point authors to the guidance behind a finding. If you already use `AGENTS.md` to guide coding tasks, the same file can help guide reviews, too. This is especially useful when contributors or coding agents are working in an unfamiliar part of a repository and may not know its history yet. In this post, we'll show where repository rules fit and how to write them well, including what we learned while testing them.

<a name="section-1816"></a>

#### Shipping more code

Coding agents can take on larger changes and work over longer horizons, helping teams move more of their ideas into code. At OpenAI, weekly PR volume has more than doubled since Q4, and we're seeing similar trends for many of our customers. More code is good: it helps teams ship new features and solve more problems. It also means more pull requests waiting for someone who knows what to look for, and code review can quickly become the bottleneck.

Review gets harder when several changes arrive at once. A diff can look completely reasonable and still break an older client or cross a boundary the author did not know about. Someone has to remember that context and share it while the author can still act on it.

<a name="section-1817"></a>

#### The review bottleneck

When more pull requests land, reviewers have less time to work out what each change is trying to do and gather the relevant context before leaving feedback. Once an author moves on to something else, even a small revision can take longer. Fast feedback helps teams make the most of faster development without asking people to become the bottleneck.

Some issues are also hard to spot from the diff alone. Renaming a response field might look like routine cleanup, but it can break clients that still depend on the existing contract. An experienced reviewer may remember why that field needs to stay; a new contributor or an agent working in the service for the first time probably won't.

<a name="section-1818"></a>

#### Rules as an interface

So how do you give a coding agent the context your team normally picks up over time? The new repository-rules interface lets you put concise, scoped review guidance in `AGENTS.md`. Codex Code Review can apply the rules that matter to a change and cite them in a finding. Instead of repeating the same explanation in every pull request, you can keep it close to the code it applies to.

As coding models become more steerable, a short, well-scoped instruction can help focus a long review on the things your team actually cares about. The [Codex repository itself keeps Code Review rules in `AGENTS.md`](https://github.com/openai/codex/blob/5c18cc0acc3734f0e78e422a7fd94ea4a2be652e/AGENTS.md#L85-L110), covering concerns such as model-visible context and breaking changes.

Here's a real example:

The Codex app-server emits an internal notification named `rawResponseItem/completed`. It is marked experimental, but Codex Cloud already consumes it. The repository's [breaking-change review rule](https://github.com/openai/codex/blob/5c18cc0acc3734f0e78e422a7fd94ea4a2be652e/AGENTS.md#L102-L110) explicitly calls out `rawResponseItem/*` as an integration surface that reviewers should preserve, even while experimental.

The [existing wire name is defined in the app-server protocol](https://github.com/openai/codex/blob/5c18cc0acc3734f0e78e422a7fd94ea4a2be652e/codex-rs/app-server-protocol/src/protocol/common.rs#L1665-L1670). Imagine a cleanup changed one line:

```diff
-RawResponseItemCompleted => "rawResponseItem/completed"
+RawResponseItemCompleted => "rawResponseItem/done"
```

The change compiles, but clients listening for the existing notification would stop receiving it. The relevant repository-rule excerpt is concise:

```md
## Code Review Rules

### Breaking changes

Search for breaking changes in external integration surfaces:

- raw response item events (`rawResponseItem/*`), even while experimental
```

For that illustrative diff, a Code Review finding could read:

> **Keep the existing `rawResponseItem/completed` notification.** Codex Cloud consumers listen for this wire name, so renaming it will break them even though the event is experimental. Keep the existing name or add a backward-compatible event, as described in `AGENTS.md`.

The Codex team [added this rule specifically to protect Codex Cloud consumers](https://github.com/openai/codex/pull/29086). Keep repository-wide rules at the root and service-specific rules in the relevant directory. During review, Codex can apply the guidance that covers the changed files and point authors to the relevant rule; an unrelated change does not need app-server context.

Rules sit alongside the other tools teams already rely on. Tests and linters work well for checks you can express deterministically; repository rules help capture the judgment that is harder to encode. Compatibility requirements and data boundaries are good places to start. Authors do not need to know every past incident or local convention before they make a change; the relevant guidance is already there.

<a name="section-1819"></a>

#### Writing rules that hold up

We tested how well Code Review could use repository guidance with an eval suite that included known rule violations and safe counterexamples. In the primary suite, rule-guided variants recovered 98% of the required custom findings, compared with 58.3% in the baseline control.

Finding a rule violation is only part of the job. We also wanted to know what happens when several rules compete for attention or a pull request is already busy. We tested both consequential violations and changes that should be left alone, then organized the results around four questions:

What we evaluated

Coverage

Can Codex surface intended violations when diffs are busy and rules
compete for attention?

Restraint

Do clean changes and valid exceptions avoid unnecessary findings?

Retention

Does Code Review continue to catch ordinary bugs outside the repository
rules?

Actionability

Does each finding identify the relevant guidance, location, and
priority?

We also tried familiar ways of writing guidance, from short bullet lists to sections owned by a specific team.

We found the same pattern while using rules in internal repositories. Codex could find and cite local guidance that a default review might miss, but broad instructions could easily create noise. Small, scoped sets with an explicit safe path helped Codex focus on what was most useful without applying a rule to every nearby change.

**Start with a consequential, non-obvious invariant.** Encode a check reviewers repeatedly explain, such as a compatibility requirement or data boundary. If removing a rule would not change the review, leave it out.

**Scope rules to the code they govern.** Put repository-wide guidance at the root and service-specific guidance in a nested `AGENTS.md`. Narrow scope keeps unrelated instructions from competing for attention and makes ownership clear.

**State the invariant and the safe path.** The `rawResponseItem/*` rule identifies the compatibility risk. “Keep the existing name or add a backward-compatible event” gives authors a clear alternative.

**Keep rules durable and current.** Describe outcomes, not function names that may change. Review updates to the rules and narrow or remove guidance that repeatedly produces noise.

Keep formatting and other mechanical checks in CI. Save repository rules for the questions a reviewer would otherwise have to ask again.

<a name="section-1820"></a>

#### Getting started

If your repository already has Codex Code Review enabled, add two or three rules to the applicable `AGENTS.md` file and open a representative pull request. If you are new to Code Review, the [Code Review quickstart](third-party/github.md) explains how to turn it on for a GitHub repository. You can also request a review directly with `@codex review`.

Start with an explanation reviewers keep repeating or a repository-specific mistake that would be consequential to miss. Try one change that should trigger the rule, one safe counterexample, and one unrelated change. Check that the first produces a useful finding and the others do not create noise, then refine the guidance from what you see.

Codex Code Review is still an additional reviewer; tests, branch protections, and required approvals continue to provide hard enforcement.

If you find yourself spending more time reviewing changes than writing them, start with one check your team keeps repeating. Add it to `AGENTS.md` and try Codex Code Review on your next pull request.

<a name="section-1821"></a>

### Custom instructions with AGENTS.md

Source: [Custom instructions with AGENTS.md](agent-configuration/agents-md.md)

Codex reads `AGENTS.md` files before doing any work. By layering global guidance with project-specific overrides, you can start each task with consistent expectations, no matter which repository you open.

<a name="section-1822"></a>

#### How Codex discovers guidance

Codex builds an instruction chain when it starts (once per run; in the TUI this usually means once per launched session). Discovery follows this precedence order:

1. **Global scope:** In your Codex home directory (defaults to `~/.codex`, unless you set `CODEX_HOME`), Codex reads `AGENTS.override.md` if it exists. Otherwise, Codex reads `AGENTS.md`. Codex uses only the first non-empty file at this level.
2. **Project scope:** Starting at the project root (typically the Git root), Codex walks down to your current working directory. If Codex cannot find a project root, it only checks the current directory. In each directory along the path, it checks for `AGENTS.override.md`, then `AGENTS.md`, then any fallback names in `project_doc_fallback_filenames`. Codex includes at most one file per directory.
3. **Merge order:** Codex concatenates files from the root down, joining them with blank lines. Files closer to your current directory override earlier guidance because they appear later in the combined prompt.

Codex skips empty files and stops adding files once the combined size reaches the limit defined by `project_doc_max_bytes` (32 KiB by default). For details on these knobs, see [Project instructions discovery](config-file/config-advanced.md). Raise the limit or split instructions across nested directories when you hit the cap.

<a name="section-1823"></a>

#### Create global guidance

Create persistent defaults in your Codex home directory so every repository inherits your working agreements.

1. Ensure the directory exists:

   ```bash
   mkdir -p ~/.codex
   ```

2. Create `~/.codex/AGENTS.md` with reusable preferences:

   ```md
   # ~/.codex/AGENTS.md

   ## Working agreements

   - Always run `npm test` after modifying JavaScript files.
   - Prefer `pnpm` when installing dependencies.
   - Ask for confirmation before adding new production dependencies.
   ```

3. Run Codex anywhere to confirm it loads the file:

   ```bash
   codex --ask-for-approval never "Summarize the current instructions."
   ```

   Expected: Codex quotes the items from `~/.codex/AGENTS.md` before proposing work.

Use `~/.codex/AGENTS.override.md` when you need a temporary global override without deleting the base file. Remove the override to restore the shared guidance.

<a name="section-1824"></a>

#### Layer project instructions

Repository-level files keep Codex aware of project norms while still inheriting your global defaults.

1. In your repository root, add an `AGENTS.md` that covers basic setup:

   ```md
   # AGENTS.md

   ## Repository expectations

   - Run `npm run lint` before opening a pull request.
   - Document public utilities in `docs/` when you change behavior.
   ```

2. Add overrides in nested directories when specific teams need different rules. For example, inside `services/payments/` create `AGENTS.override.md`:

   ```md
   # services/payments/AGENTS.override.md

   ## Payments service rules

   - Use `make test-payments` instead of `npm test`.
   - Never rotate API keys without notifying the security channel.
   ```

3. Start Codex from the payments directory:

   ```bash
   codex --cd services/payments --ask-for-approval never "List the instruction sources you loaded."
   ```

   Expected: Codex reports the global file first, the repository root `AGENTS.md` second, and the payments override last.

Codex stops searching once it reaches your current directory, so place overrides as close to specialized work as possible.

Here is a sample repository after you add a global file and a payments-specific override:

<a name="section-1825"></a>

#### Add code review rules

For [Codex code review in GitHub](third-party/github.md),
add a `## Code Review Rules` section to the `AGENTS.md` closest to the code the
rules govern. Put repository-wide checks at the root and service-specific
checks in a nested file.

```md
## Code Review Rules

### Experiment cohorts

- Do not filter treatment comparisons on post-exposure behavior, including conversion or retention.
  Safe path: build cohorts from assignment or exposure; report conversion as an outcome.
```

Keep rules concise, explain the behavior to flag and any safe path or
exception, and reserve formatting and lint checks for CI. See [Customize what
Codex reviews](https://learn.chatgpt.com/docs/third-party/github#customize-what-codex-reviews) for
setup and rule-writing guidance.

<a name="section-1826"></a>

#### Customize fallback filenames

If your repository already uses a different filename (for example `TEAM_GUIDE.md`), add it to the fallback list so Codex treats it like an instructions file.

1. Edit your Codex configuration:

   ```toml
   # ~/.codex/config.toml
   project_doc_fallback_filenames = ["TEAM_GUIDE.md", ".agents.md"]
   project_doc_max_bytes = 65536
   ```

2. Restart Codex or run a new command so the updated configuration loads.

Now Codex checks each directory in this order: `AGENTS.override.md`, `AGENTS.md`, `TEAM_GUIDE.md`, `.agents.md`. Filenames not on this list are ignored for instruction discovery. The larger byte limit allows more combined guidance before truncation.

With the fallback list in place, Codex treats the alternate files as instructions:

Set the `CODEX_HOME` environment variable when you want a different profile, such as a project-specific automation user:

```bash
CODEX_HOME=$(pwd)/.codex codex exec "List active instruction sources"
```

Expected: The output lists files relative to the custom `.codex` directory.

<a name="section-1827"></a>

#### Verify your setup

- Run `codex --ask-for-approval never "Summarize the current instructions."` from a repository root. Codex should echo guidance from global and project files in precedence order.
- Use `codex --cd subdir --ask-for-approval never "Show which instruction files are active."` to confirm nested overrides replace broader rules.
- To audit which instruction files Codex loaded, opt into a plaintext TUI log with `codex -c log_dir=./.codex-log` and check `./.codex-log/codex-tui.log`, or inspect the most recent `session-*.jsonl` file if you enabled session logging.
- If instructions look stale, restart Codex in the target directory. Codex rebuilds the instruction chain on every run (and at the start of each TUI session), so there is no cache to clear manually.

<a name="section-1828"></a>

#### Troubleshoot discovery issues

- **Nothing loads:** Verify you are in the intended repository and that `codex status` reports the workspace root you expect. Ensure instruction files contain content; Codex ignores empty files.
- **Wrong guidance appears:** Look for an `AGENTS.override.md` higher in the directory tree or under your Codex home. Rename or remove the override to fall back to the regular file.
- **Codex ignores fallback names:** Confirm you listed the names in `project_doc_fallback_filenames` without typos, then restart Codex so the updated configuration takes effect.
- **Instructions truncated:** Raise `project_doc_max_bytes` or split large files across nested directories to keep critical guidance intact.
- **Profile confusion:** Run `echo $CODEX_HOME` before launching Codex. A non-default value points Codex at a different home directory than the one you edited.

<a name="section-1829"></a>

#### Next steps

- Visit the official [AGENTS.md](https://agents.md) website for more information.
- Review [Prompting Codex](prompting.md) for conversational patterns that pair well with persistent guidance.

<a name="section-1830"></a>

### Custom Prompts

Source: [Custom Prompts](custom-prompts.md)

Custom prompts are deprecated. Use [skills](build-skills.md) for reusable
instructions that Codex can invoke explicitly or implicitly.

Custom prompts (deprecated) let you turn Markdown files into reusable prompts that you can invoke as slash commands in both the Codex CLI and the Codex IDE extension.

Custom prompts require explicit invocation and live in your local Codex home directory (for example, `~/.codex`), so they're not shared through your repository. If you want to share a prompt (or want Codex to implicitly invoke it), [use skills](build-skills.md).

1. Create the prompts directory:

   ```bash
   mkdir -p ~/.codex/prompts
   ```

2. Create `~/.codex/prompts/draftpr.md` with reusable guidance:

   ```markdown
   ---
   description: Prep a branch, commit, and open a draft PR
   argument-hint: [FILES=<paths>] [PR_TITLE="<title>"]
   ---

   Create a branch named `dev/<feature_name>` for this work.
   If files are specified, stage them first: $FILES.
   Commit the staged changes with a clear message.
   Open a draft PR on the same branch. Use $PR_TITLE when supplied; otherwise write a concise summary yourself.
   ```

3. Restart Codex so it loads the new prompt (restart your CLI session, and reload the IDE extension if you are using it).

Expected: Typing `/prompts:draftpr` in the slash command menu shows your custom command with the description from the front matter and hints that files and a PR title are optional.

<a name="section-1831"></a>

#### Add metadata and arguments

Codex reads prompt metadata and resolves placeholders the next time the session starts.

- **Description:** Shown under the command name in the popup. Set it in YAML front matter as `description:`.
- **Argument hint:** Document expected parameters with `argument-hint: KEY=`.
- **Positional placeholders:** `$1` through `$9` expand from space-separated arguments you provide after the command. `$ARGUMENTS` includes them all.
- **Named placeholders:** Use uppercase names like `$FILE` or `$TICKET_ID` and supply values as `KEY=value`. Quote values with spaces (for example, `FOCUS="loading state"`).
- **Literal dollar signs:** Write `$$` to emit a single `$` in the expanded prompt.

After editing prompt files, restart Codex or open a new chat so the updates load. Codex ignores non-Markdown files in the prompts directory.

<a name="section-1832"></a>

#### Invoke and manage custom commands

1. In Codex (CLI or IDE extension), type `/` to open the slash command menu.
2. Enter `prompts:` or the prompt name, for example `/prompts:draftpr`.
3. Supply required arguments:

   ```text
   /prompts:draftpr FILES="src/pages/index.astro src/lib/api.ts" PR_TITLE="Add hero animation"
   ```

4. Press Enter to send the expanded instructions (skip either argument when you don't need it).

Expected: Codex expands the content of `draftpr.md`, replacing placeholders with the arguments you supplied, then sends the result as a message.

Manage prompts by editing or deleting files under `~/.codex/prompts/`. Codex scans only the top-level Markdown files in that folder, so place each custom prompt directly under `~/.codex/prompts/` rather than in subdirectories.

<a name="section-1833"></a>

### Customization

Source: [Customization](customization/overview.md)

Customization is how you make Codex work the way your team works.

In Codex, customization comes from a few layers that work together:

- **Project guidance (`AGENTS.md`)** for persistent instructions
- **[Memories](customization/memories.md)** for useful context learned from prior work
- **Skills** for reusable workflows and domain expertise
- **[MCP](extend/mcp.md)** for access to external tools and shared systems
- **[Subagents](agent-configuration/subagents.md)** for delegating work to specialized subagents

These are complementary, not competing. `AGENTS.md` shapes behavior, memories
carry local context forward, skills package repeatable processes, and
[MCP](extend/mcp.md) connects Codex to systems outside the local workspace.

<a name="section-1834"></a>

#### AGENTS Guidance

`AGENTS.md` gives Codex durable project guidance that travels with your repository and applies before the agent starts work. Keep it small.

Use it for the rules you want Codex to follow every time in a repo, such as:

- Build and test commands
- Review expectations
- repo-specific conventions
- Directory-specific instructions

When the agent makes incorrect assumptions about your codebase, correct them in `AGENTS.md` and ask the agent to update `AGENTS.md` so the fix persists. Treat it as a feedback loop.

**Updating `AGENTS.md`:** Start with only the instructions that matter. Codify recurring review feedback, put guidance in the closest directory where it applies, and tell the agent to update `AGENTS.md` when you correct something so future sessions inherit the fix.

<a name="section-1835"></a>

#### When to update `AGENTS.md`

- **Repeated mistakes**: If the agent makes the same mistake repeatedly, add a rule.
- **Too much reading**: If it finds the right files but reads too many documents, add routing guidance (which directories/files to prioritize).
- **Recurring PR feedback**: If you leave the same feedback more than once, codify it.
- **Automate drift checks**: Use [scheduled tasks](automations.md) to run recurring checks (for example, daily) that look for guidance gaps and suggest what to add to `AGENTS.md`.

Pair `AGENTS.md` with infrastructure that enforces those rules: pre-commit hooks, linters, and type checkers catch issues before you see them, so the system gets smarter about preventing recurring mistakes.

Codex can load guidance from multiple locations: a global file in your Codex home directory (for you as a developer) and repo-specific files that teams can check in. Files closer to the working directory take precedence.
Use the global file to shape how Codex communicates with you (for example, review style, verbosity, and defaults), and keep repo files focused on team and codebase rules.

[Custom instructions with AGENTS.md](agent-configuration/agents-md.md)

<a name="section-1836"></a>

#### Skills

Skills give Codex reusable capabilities for repeatable workflows.
Skills are often the best fit for reusable workflows because they support richer instructions, scripts, and references while staying reusable across tasks.
Skills are loaded and visible to the agent (at least their metadata), so Codex can discover and choose them implicitly. This keeps rich workflows available without bloating context up front.

Use skill folders to author and iterate on workflows locally. If a plugin
already exists for the workflow, install it first to reuse a proven setup. When
you want to distribute your own workflow across teams or bundle it with
connectors, package it as a [plugin](build-plugins.md). Skills remain the
authoring format; plugins are the installable distribution unit.

A skill is typically a `SKILL.md` file plus optional scripts, references, and assets.

The skill directory can include a `scripts/` folder with CLI scripts that Codex invokes as part of the workflow (for example, seed data or run validations). When the workflow needs external systems (issue trackers, design tools, docs servers), pair the skill with [MCP](extend/mcp.md).

Example `SKILL.md`:

```md
---
name: commit
description: Stage and commit changes in semantic groups. Use when the user wants to commit, organize commits, or clean up a branch before pushing.
---

1. Do not run `git add .`. Stage files in logical groups by purpose.
2. Group into separate commits: feat → test → docs → refactor → chore.
3. Write concise commit messages that match the change scope.
4. Keep each commit focused and reviewable.
```

Use skills for:

- Repeatable workflows (release steps, review routines, docs updates)
- Team-specific expertise
- Procedures that need examples, references, or helper scripts

Skills can be global (in your user directory, for you as a developer) or repo-specific (checked into `.agents/skills`, for your team). Put repo skills in `.agents/skills` when the workflow applies to that project; use your user directory for skills you want across all repos.

| Layer  | Global               | repo                                           |
| :----- | :------------------- | :--------------------------------------------- |
| AGENTS | `~/.codex/AGENTS.md` | `AGENTS.md` in repo root or nested directories |
| Skills | `~/.agents/skills`   | `.agents/skills` in repo                       |

Codex uses progressive disclosure for skills:

- It starts with metadata (`name`, `description`) for discovery
- It loads `SKILL.md` only when a skill is chosen
- It reads references or runs scripts only when needed

Skills can be invoked explicitly, and Codex can also choose them implicitly when the task matches the skill description. Clear skill descriptions improve triggering reliability.

[Build skills](build-skills.md)

<a name="section-1837"></a>

#### MCP

MCP (Model Context Protocol) is the standard way to connect Codex to external tools and context providers.
It's especially useful for remotely hosted systems such as Figma, Linear, GitHub, or internal knowledge services your team depends on.

Use MCP when Codex needs capabilities that live outside the local repo, such as issue trackers, design tools, browsers, or shared documentation systems.

One way to think about it:

- **Host**: Codex
- **Client**: the MCP connection inside Codex
- **Server**: the external tool or context provider

MCP servers can expose:

- **Tools** (actions)
- **Resources** (readable data)
- **Prompts** (reusable prompt templates)

This separation helps you reason about trust and capability boundaries. Some servers mainly provide context, while others expose powerful actions.

In practice, MCP is often most useful when paired with skills:

- A skill defines the workflow and names the MCP tools to use

[Model Context Protocol](extend/mcp.md)

<a name="section-1838"></a>

#### Subagents

You can create different agents with different roles and prompt them to use tools differently. For example, one agent might run specific testing commands and configurations, while another has MCP servers that fetch production logs for debugging. Each subagent stays focused and uses the right tools for its job.

[Subagents](agent-configuration/subagents.md)

<a name="section-1839"></a>

#### Skills + MCP together

Skills plus MCP is where it all comes together: skills define repeatable workflows, and MCP connects them to external tools and systems.
If a skill depends on MCP, declare that dependency in `agents/openai.yaml` so Codex can install and wire it automatically (see [Build skills](build-skills.md)).

<a name="section-1840"></a>

#### Next step

Build in this order:

1. [Custom instructions with AGENTS.md](agent-configuration/agents-md.md) so Codex follows your repo conventions. Add pre-commit hooks and linters to enforce those rules.
2. Install a [plugin](plugins.md) when a reusable workflow already exists. Otherwise, create a [skill](build-skills.md) and package it as a plugin when you want to share it.
3. [MCP](extend/mcp.md) when workflows need external systems (Linear, GitHub, docs servers, design tools).
4. [Subagents](agent-configuration/subagents.md) when you're ready to delegate noisy or specialized tasks to subagents.

<a name="section-1841"></a>

### Define tools

Source: [Define tools](https://developers.openai.com/plugins/plan/tools.md)

Tools are the actions and data that a plugin's MCP server exposes to ChatGPT
and Codex. Define them after you
[brainstorm use cases](https://developers.openai.com/plugins/plan/use-case) and before you implement the
server.

Every tool should help complete a user goal. Do not mirror an internal API
without considering how people will ask for and use the capability.

<a name="section-1842"></a>

#### Map use cases to tools

For each supported use case:

1. Write the outcome the user expects.
2. List the information required to produce that outcome.
3. Identify the reads, writes, or external actions the server must perform.
4. Group operations that represent one coherent action.
5. Split operations when they have different permissions, safety risks, or
   confirmation requirements.

For example, a project plugin might expose:

- `list_projects` to find projects.
- `get_project` to inspect one project.
- `create_project` to create a project.
- `update_project` to change project details.
- `archive_project` to perform a consequential state change.

Separate read and write behavior so the model and user can distinguish
information retrieval from actions that change state.

<a name="section-1843"></a>

#### Define each contract

Record the following for every proposed tool:

| Field            | What to define                                                       |
| ---------------- | -------------------------------------------------------------------- |
| Name             | A stable, action-oriented identifier.                                |
| Title            | A concise human-readable action.                                     |
| Description      | The user goal and conditions that should trigger the tool.           |
| Input schema     | Required and optional parameters, types, allowed values, and limits. |
| Output schema    | Structured fields the model can inspect and reuse.                   |
| Authorization    | The account, role, or resource access the server must verify.        |
| Side effects     | Data or external state the tool can change.                          |
| Failure behavior | Errors the model can explain or recover from.                        |

Use explicit inputs. Do not depend on the model guessing identifiers, account
scope, or other values that are required for correctness.

Return stable identifiers and enough structured information for follow-up
calls. Keep secrets, access tokens, internal diagnostics, and unnecessary
personal data out of results.

<a name="section-1844"></a>

#### Write descriptions for selection

The model uses tool descriptions to decide when a tool fits a request. Describe
the user intent, not the implementation.

Good descriptions:

- State what the tool does.
- Explain when to use it.
- Distinguish it from similar tools.
- Call out important limits or prerequisites.

Avoid descriptions that only restate the tool name or expose internal service
terminology that users do not know.

<a name="section-1845"></a>

#### Plan safety annotations

Assign annotations based on actual behavior. See the MCP
[`ToolAnnotations`
schema](https://modelcontextprotocol.io/specification/2025-11-25/schema#toolannotations)
for the canonical definitions, defaults, and interactions between these hints:

- `readOnlyHint` is `true` only when the tool cannot change state.
- `destructiveHint` is `true` when the tool can cause irreversible or difficult
  to reverse outcomes.
- `openWorldHint` is `true` when the tool accesses the public internet or
  open-ended external entities, including through read-only actions such as
  web search. A bounded private account or workspace isn't open-world solely
  because it is externally hosted.

Annotations do not replace server-side authorization, input validation, or
confirmation for consequential actions.

<a name="section-1846"></a>

#### Check coverage and boundaries

Compare the proposed tools with the complete use-case inventory:

1. Confirm that every supported use case has a path to a useful result.
2. Identify tools that do not serve a documented use case.
3. Look for missing reads that users need before taking a write action.
4. Verify that unsupported requests produce an understandable limitation
   instead of an unsafe approximation.
5. Test whether two similar tools have overlapping descriptions that could
   confuse selection.

Keep the resulting tool plan as an implementation and evaluation checklist.
Then [build the MCP server](https://developers.openai.com/plugins/build/mcp-server) and test each contract
with representative, invalid, and unauthorized inputs.

<a name="section-1847"></a>

### Docs MCP

Source: [Docs MCP](https://developers.openai.com/learn/docs-mcp.md)

OpenAI hosts a public Model Context Protocol (MCP) server for documentation on `developers.openai.com`, `platform.openai.com`, and `learn.chatgpt.com`.

**Server URL (streamable HTTP):** `https://developers.openai.com/mcp`

<a name="section-1848"></a>

#### What it provides

- Read-only access to OpenAI developer documentation (search + page content).
- A way to pull documentation into your agent's context while you work.

This MCP server is documentation-only. It does not call the OpenAI API on your
behalf.

<a name="section-1849"></a>

#### Quickstart

You can connect Codex to [MCP servers](extend/mcp.md) in the [CLI](codex/cli.md) or [IDE extension](codex/ide.md). The configuration is shared between both so you only have to set it up once.

    Add the server using the Codex CLI:

```bash
codex mcp add openaiDeveloperDocs --url https://developers.openai.com/mcp
```

    Verify it's configured:

```bash
codex mcp list
```

    Alternatively, you can add it in `~/.codex/config.toml` directly:

```toml
[mcp_servers.openaiDeveloperDocs]
url = "https://developers.openai.com/mcp"
```

    To have Codex reliably use the MCP server, add this snippet to your `AGENTS.md`:

```text
Always use the OpenAI developer documentation MCP server if you need to work with the OpenAI API, plugins, ChatGPT, Codex,… without me having to explicitly ask.
```

    VS Code supports MCP servers when using GitHub Copilot in Agent mode.

    Click the following link to add the Docs MCP to VS Code:

    [Install in VS Code](vscode:mcp/install?%7B%22name%22%3A%20%22openaiDeveloperDocs%22%2C%20%22type%22%3A%20%22http%22%2C%20%22url%22%3A%20%22https%3A//developers.openai.com/mcp%22%7D)

    Alternatively, you can manually add a `.vscode/mcp.json` in your project root:

```json
{
  "servers": {
    "openaiDeveloperDocs": {
      "type": "http",
      "url": "https://developers.openai.com/mcp"
    }
  }
}
```

    To have VS Code reliably use the MCP server, add this snippet to your `AGENTS.md`:

```text
Always use the OpenAI developer documentation MCP server if you need to work with the OpenAI API, plugins, ChatGPT, Codex,… without me having to explicitly ask.
```

    Open Copilot Chat, switch to **Agent** mode, enable the server in the tools picker, and ask an OpenAI-related question like:

> Look up the request schema for Responses API tools in the OpenAI developer docs and summarize the required fields.

    Cursor has native MCP support and reads configuration from `mcp.json`.

    Install with Cursor:

    [Install in Cursor](https://cursor.com/en-US/install-mcp?name=openaiDeveloperDocs&config=eyJ1cmwiOiAiaHR0cHM6Ly9kZXZlbG9wZXJzLm9wZW5haS5jb20vbWNwIn0%3D)

    Alternatively, create a `~/.cursor/mcp.json` (macOS/Linux) and add:

```json
{
  "mcpServers": {
    "openaiDeveloperDocs": {
      "url": "https://developers.openai.com/mcp"
    }
  }
}
```

    To have Cursor reliably use the MCP server, add this snippet to your `AGENTS.md`:

```text
Always use the OpenAI developer documentation MCP server if you need to work with the OpenAI API, plugins, ChatGPT, Codex,… without me having to explicitly ask.
```

    Restart Cursor and ask Cursor's agent an OpenAI-related question like:

> Look up the request schema for Responses API tools in the OpenAI developer docs and summarize the required fields.

    Claude Code supports remote HTTP MCP servers through the `claude mcp` CLI.

    Add the Docs MCP server from the project where you use Claude Code:

```bash
claude mcp add --transport http openaiDeveloperDocs https://developers.openai.com/mcp
```

    Verify it's configured:

```bash
claude mcp list
```

    To make the server available across all Claude Code projects on your machine, add it with user scope:

```bash
claude mcp add --transport http --scope user openaiDeveloperDocs https://developers.openai.com/mcp
```

    In Claude Code, run `/mcp` to confirm the server is connected. Then ask an OpenAI-related question like:

> Look up the request schema for Responses API tools in the OpenAI developer docs and summarize the required fields.

<a name="section-1850"></a>

#### Tips

- If you don't have the snippet in the AGENTS.md file, you need to explicitly tell your agent to consult the Docs MCP server for the answer.
- If you have more than one MCP server, keep server names short and descriptive to aid the agent in selecting the server.

<a name="section-1851"></a>

#### OpenAI Docs Skill

If you use skills in your AI tooling, pair this MCP server with the
[OpenAI Docs Skill](https://github.com/openai/skills/blob/main/skills/.curated/openai-docs/SKILL.md).
It tells the agent to use Docs MCP tools first for OpenAI questions, then fall back to official OpenAI domains.

1. Install the skill from the [OpenAI skills repository](https://github.com/openai/skills).
2. Confirm you configured this Docs MCP server at `https://developers.openai.com/mcp`.
3. Enable the skill for your project or session in your agent tooling.
4. Ask OpenAI product/API questions and request citations so answers stay traceable to docs sources.

<a name="section-1852"></a>

### Examples

Source: [Examples](https://developers.openai.com/plugins/build/examples.md)

<a name="section-1853"></a>

#### Overview

The Pizzaz demo bundles several UI components so you can see the full tool
surface area end to end. The following sections walk through the MCP server and
the component implementations that power those tools.
You can find Pizzaz and other examples in our
[examples repository on GitHub](https://github.com/openai/openai-apps-sdk-examples).

Use these examples as blueprints when you assemble your plugin's MCP server and
optional UI.

<a name="section-1854"></a>

### Hooks

Source: [Hooks](hooks.md)

Hooks are an extensibility framework for Codex. They let you run scripts or MCP
tools during the agentic loop, enabling features such as:

- Send the chat to a custom logging/analytics engine
- Scan your team's prompts to block accidentally pasting API keys
- Summarize chats to create persistent memories automatically
- Run a custom validation check when a chat turn stops, enforcing standards
- Customize prompting when in a certain directory

How hooks run:

- Matching hooks from multiple files all run.
- Multiple matching command hooks for the same event are launched concurrently,
  so one hook can't prevent another matching hook from starting.
- Non-managed hooks must be reviewed and trusted before they run.

Hooks run at different points in a conversation:

| When                              | Hooks                                                                                                                     |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| During a turn                     | `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PreCompact`, `PostCompact`, `UserPromptSubmit`, `SubagentStop`, `Stop` |
| For each model request attempt    | `PreModelRequest`, `PostModelRequest`                                                                                     |
| When you interrupt an active turn | `Interrupt` (doesn't run for subagents)                                                                                   |
| When a session or subagent starts | `SessionStart`, `SubagentStart`                                                                                           |
| When the main thread ends         | `SessionEnd` (doesn't run for subagents)                                                                                  |

<a name="section-1855"></a>

#### Where Codex looks for hooks

Local Codex looks for `hooks.json` in the locations below. In each directory,
you can also declare hooks inline under `[hooks]` in `config.toml`.

| Scope                    | `hooks.json` location                   |
| ------------------------ | --------------------------------------- |
| System (macOS and Linux) | `/etc/codex/hooks.json`                 |
| System (Windows)         | `%ProgramData%\OpenAI\Codex\hooks.json` |
| User                     | `$CODEX_HOME/hooks.json`                |
| Trusted project          | `.codex/hooks.json`                     |

If `CODEX_HOME` is unset, the user file is `~/.codex/hooks.json` on macOS and
Linux and `%USERPROFILE%\.codex\hooks.json` on Windows.

Codex discovers a standalone `hooks.json` without a sibling `config.toml` or a
reference in `requirements.toml`. If you move or remove the system file, Codex
skips that source the next time it loads hooks. Use file and directory
permissions to control who can edit or move it. Administrators can also declare
hooks directly in [`requirements.toml`](codex-manual--part-5.md#section-1865).

Codex checks `.codex` directories from the project root to the working directory
and loads hooks only from trusted project layers. In a linked Git worktree, a
project layer can read hooks from the corresponding directory in the main
checkout. User and system hooks can still load in untrusted projects.

Enabled plugins can also supply [bundled hooks](codex-manual--part-5.md#section-1866) through
their manifest or, by default, `hooks/hooks.json` in the plugin root. See [Build
plugins](https://developers.openai.com/plugins/build/plugins#bundled-mcp-servers-and-lifecycle-hooks) for the
plugin packaging rules.

Codex combines matching hooks across sources. If two files register the same
command for an event, Codex can run it twice when that event occurs. When a
layer declares hooks in both `hooks.json` and `config.toml`, Codex loads both
and warns at startup. Prefer one format per layer.

<a name="section-1856"></a>

#### Review and trust hooks

Codex lists configured hooks before deciding which ones can run. Before a
non-managed hook can run, Codex requires you to review and trust the exact hook
definition. Codex records trust against the hook's current hash, so new or
changed hooks are marked for review and skipped until trusted.

Use `/hooks` in the CLI to inspect hook sources, review new or changed hooks,
trust hooks, or disable individual non-managed hooks. If hooks need review at
startup, Codex prints a warning that tells you to open `/hooks`.

Managed hooks from system, MDM, cloud, or `requirements.toml` sources are marked
as managed, trusted by policy, and can't be disabled from the user hook browser.

For one-off automation that already vets hook sources outside Codex, pass
`--dangerously-bypass-hook-trust` to run enabled hooks without requiring
persisted hook trust for that invocation.

<a name="section-1857"></a>

#### Config shape

Hooks are organized in three levels:

- A hook event such as `PreToolUse`, `PostToolUse`, `PreCompact`,
  `SubagentStart`, or `Stop`
- A matcher group that decides when that event matches
- One or more hook handlers that run when the matcher group matches

```json
{
  "description": "Optional lifecycle hooks for this workspace.",
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|resume",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.codex/hooks/session_start.py",
            "statusMessage": "Loading session notes",
            "additionalContextLimit": 5000
          }
        ]
      }
    ],
    "SessionEnd": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.codex/hooks/session_end.py",
            "timeout": 3
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/pre_tool_use_policy.py\"",
            "statusMessage": "Checking Bash command"
          }
        ]
      }
    ],
    "PermissionRequest": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/permission_request.py\"",
            "statusMessage": "Checking approval request"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/post_tool_use_review.py\"",
            "statusMessage": "Reviewing Bash output"
          }
        ]
      }
    ],
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/user_prompt_submit_data_flywheel.py\""
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "/usr/bin/python3 \"$(git rev-parse --show-toplevel)/.codex/hooks/stop_continue.py\"",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

Notes:

- `description` is optional top-level metadata for a `hooks.json` file. It
  doesn't change which hooks run.
- `timeout` is in seconds.
- If `timeout` is omitted, Codex uses `600` seconds for most hooks.
  - `SessionEnd` and `Interrupt` use `1` second by default and support up to `3` seconds.
- `statusMessage` is optional.
- `additionalContextLimit` sets how much `additionalContext` a command hook can
  send to the model before Codex saves the full text to disk and sends a shorter
  preview instead. See [Large hook output](codex-manual--part-5.md#section-1871).
- `commandWindows` is an optional Windows-only command override. In TOML, use
  `command_windows` or `commandWindows`.
- Set `async` to `true` to [run a command hook in the
  background](#run-hooks-in-the-background).
- `command` and `mcp_tool` handlers are supported. `prompt` and `agent`
  handlers are parsed but skipped.
- Commands run with the session `cwd` as their working directory.
- For repo-local hooks, prefer resolving from the git root instead of using a
  relative path such as `.codex/hooks/...`. Codex may be started from a
  subdirectory, and a git-root-based path keeps the hook location stable.

Equivalent inline TOML in `config.toml`:

```toml
[[hooks.SessionStart]]
matcher = "^compact$"

[[hooks.SessionStart.hooks]]
type = "command"
command = '/usr/bin/python3 "$(git rev-parse --show-toplevel)/.codex/hooks/session_start.py"'
additionalContextLimit = 5000

[[hooks.PreToolUse]]
matcher = "^Bash$"

[[hooks.PreToolUse.hooks]]
type = "command"
command = '/usr/bin/python3 "$(git rev-parse --show-toplevel)/.codex/hooks/pre_tool_use_policy.py"'
timeout = 30
statusMessage = "Checking Bash command"

[[hooks.PostToolUse]]
matcher = "^Bash$"

[[hooks.PostToolUse.hooks]]
type = "command"
command = '/usr/bin/python3 "$(git rev-parse --show-toplevel)/.codex/hooks/post_tool_use_review.py"'
timeout = 30
statusMessage = "Reviewing Bash output"
```

<a name="section-1858"></a>

#### MCP tool hooks

An MCP tool hook lets a lifecycle event call a tool on an already-connected MCP
server. It sends structured arguments directly to the tool and uses the same
trust review and output contract as a command hook.

<a name="section-1859"></a>

#### Configure an MCP tool hook

This hook asks the `scanner` MCP server to scan each patch after Codex writes or
edits files:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "mcp_tool",
            "server": "scanner",
            "tool": "scan_patch",
            "input": { "patch": "${tool_input.command}" },
            "timeout": 30,
            "statusMessage": "Scanning edited files"
          }
        ]
      }
    ]
  }
}
```

| Field           | Meaning                                                          |
| --------------- | ---------------------------------------------------------------- |
| `type`          | Must be `mcp_tool`.                                              |
| `server`        | Required name of an already-connected MCP server.                |
| `tool`          | Required name of a tool exposed by that server.                  |
| `input`         | Optional JSON object of argument templates. Defaults to `{}`.    |
| `timeout`       | Optional active execution timeout in seconds. Defaults to `600`. |
| `statusMessage` | Optional message shown while the hook runs.                      |

<a name="section-1860"></a>

#### Expand arguments from the hook event

Use `${field.nested}` to read a dotted field from the hook event. A placeholder
that fills an entire value keeps its JSON type. A placeholder inside a larger
string is rendered as text. Codex expands objects and arrays recursively.

For an event containing `{"tool_input":{"file_path":"src/main.rs","count":3}}`,
this argument template:

```json
{
  "path": "${tool_input.file_path}",
  "count": "${tool_input.count}",
  "message": "Scanning ${tool_input.file_path}"
}
```

becomes:

```json
{
  "path": "src/main.rs",
  "count": 3,
  "message": "Scanning src/main.rs"
}
```

<a name="section-1861"></a>

#### Execution and lifecycle

- Hooks use an existing MCP connection. They don't start or reconnect servers.
- A hook can block an operation when the tool returns a blocking decision.
  Errors, missing servers, and unavailable tools don't block the operation.
- MCP tool hooks run synchronously. They don't request tool approval or trigger
  other hooks.
- The shorter hook or server timeout applies. Time spent waiting for an MCP
  elicitation response doesn't count against the timeout.
- `SessionStart` hooks can run before an MCP server is ready. If that happens,
  they don't block the session.
- `SessionEnd` doesn't support MCP tool hooks.

<a name="section-1862"></a>

#### Turn hooks off

Hooks are enabled by default. To turn them off in `config.toml`, set:

```toml
[features]
hooks = false
```

Use `hooks` as the feature key. `codex_hooks` still works as a
deprecated alias. Admins can force hooks off the same way in
`requirements.toml` with `[features].hooks = false`.

<a name="section-1863"></a>

#### Managed hooks from `requirements.toml`

Choose hooks for the environment that coordinates the task.

<a name="section-1864"></a>

#### Hooks with cloud orchestration

In workspaces with managed policy and remote hooks enabled, Work Cloud with local computer access and dots can call an MCP service at supported task and tool events. These calls use the `mcp_tool` handlers your workspace admin configures in [Agent Security](enterprise/agent-security.md). Work Cloud without local computer access and personal accounts do not use these enterprise hooks.

Cloud orchestration supports only Global MCP hooks, even when a tool runs on a connected computer. It does not support command, prompt, or agent handlers, hooks from local configuration, plugins, or local directories, environment-scoped hooks, or `SessionEnd` MCP hooks. Local-only Work and Codex threads continue to support their existing hooks when both orchestration and execution are local.

A supported hook can block an action by returning an explicit denial. A `PreToolUse` error, timeout, or malformed response can let the tool run. MCP hooks provide only part of the audit trail. For rollout checks and audit coverage, see [Check hooks and network compatibility](enterprise/cloud-local-access.md).

<a name="section-1865"></a>

#### Managed hooks in local Codex

Define local Codex hooks under `[hooks]` in `requirements.toml`.
To enforce managed hooks even for users who disabled hooks locally, pin
`[features].hooks = true` in `requirements.toml` alongside `[hooks]`. To ignore
user, project, session, and plugin hooks while still allowing administrator
managed hooks, set `allow_managed_hooks_only = true`.

```toml
allow_managed_hooks_only = true

[features]
hooks = true

[hooks]
managed_dir = "/enterprise/hooks"
windows_managed_dir = 'C:\enterprise\hooks'

[[hooks.PreToolUse]]
matcher = "^Bash$"

[[hooks.PreToolUse.hooks]]
type = "command"
command = "python3 /enterprise/hooks/pre_tool_use_policy.py"
command_windows = 'py -3 C:\enterprise\hooks\pre_tool_use_policy.py'
timeout = 30
statusMessage = "Checking managed Bash command"
```

Notes for managed hooks:

- `managed_dir` (macOS and Linux) and `windows_managed_dir` (Windows) describe
  where you install scripts for the hooks declared in `requirements.toml`.
  Setting either directory doesn't add a `hooks.json` search location.
- Codex doesn't distribute the scripts in `managed_dir`; your enterprise
  tooling must install and update them separately.
- Managed hook commands should use absolute script paths under the configured
  managed directory.
- `allow_managed_hooks_only = true` skips hooks from user, project, session, and
  plugin sources, but still loads managed hooks from `requirements.toml` and
  other managed config layers.

<a name="section-1866"></a>

#### Plugin-bundled hooks

When a plugin is enabled, Codex can load lifecycle hooks from that plugin
alongside user, project, and managed hooks.

By default, Codex looks for `hooks/hooks.json` inside the plugin root. A plugin
manifest can override that default with a `hooks` entry in
`.codex-plugin/plugin.json`. The manifest entry can be a `./`-prefixed path, an
array of `./`-prefixed paths, an inline hooks object, or an array of inline
hooks objects.

```json
{
  "name": "repo-policy",
  "hooks": "./hooks/hooks.json"
}
```

Manifest hook paths are resolved relative to the plugin root and must stay
inside that root. If a manifest defines `hooks`, Codex uses those manifest
entries instead of the default `hooks/hooks.json`.

Plugin hook commands receive these environment variables:

- `PLUGIN_ROOT` is a Codex-specific extension that points to the installed
  plugin root.
- `PLUGIN_DATA` is a Codex-specific extension that points to the plugin's
  writable data directory.
- Codex also sets `CLAUDE_PLUGIN_ROOT` and `CLAUDE_PLUGIN_DATA` for
  compatibility with existing plugin hooks.

Plugin hooks use the same event schema as other hooks. Review and trust them
before they run. In the CLI, open `/hooks`. In the desktop app, select
**Review hooks** in the composer or open **Settings > Hooks**.
If a plugin update changes a bundled script,
Codex requires a new review even if the hook definition stays the same.

<a name="section-1867"></a>

#### Matcher patterns

The `matcher` field is a regex string that filters when hooks fire. Use `"*"`,
`""`, or omit `matcher` entirely to match every occurrence of a supported
event.

Only some current Codex events honor `matcher`:

| Event                                 | What `matcher` filters | Notes                                                          |
| ------------------------------------- | ---------------------- | -------------------------------------------------------------- |
| `PermissionRequest`                   | tool name              | Support includes `Bash`, `apply_patch`\*, and MCP tool names   |
| `PostToolUse`                         | tool name              | See [Tool coverage](codex-manual--part-5.md#section-1868)                            |
| `PostCompact`                         | compaction trigger     | Values are `manual` or `auto`                                  |
| `PreModelRequest`, `PostModelRequest` | not supported          | Both events run for each model request attempt                 |
| `PreCompact`                          | compaction trigger     | Values are `manual` or `auto`                                  |
| `PreToolUse`                          | tool name              | See [Tool coverage](codex-manual--part-5.md#section-1868)                            |
| `SessionEnd`                          | end reason             | Currently only `other`                                         |
| `SessionStart`                        | start source           | Values are `startup`, `resume`, `clear`, `compact`, and `fork` |
| `SubagentStart`                       | subagent type          | Values depend on the subagent that starts                      |
| `SubagentStop`                        | subagent type          | Values depend on the subagent that stops                       |
| `UserPromptSubmit`                    | not supported          | Any configured `matcher` is ignored for this event             |
| `Stop`                                | not supported          | Any configured `matcher` is ignored for this event             |
| `Interrupt`                           | not supported          | Any configured `matcher` is ignored for this event             |

\*For `apply_patch`, `matcher` values can also use `Edit` or `Write`.

Examples:

- `Bash`
- `^apply_patch$`
- `Edit|Write`
- `mcp__filesystem__read_file`
- `mcp__filesystem__.*`
- `startup|resume|clear|compact|fork`
- `manual|auto`

<a name="section-1868"></a>

#### Tool coverage

`PreToolUse` and `PostToolUse` can observe more than shell and MCP calls. Most
local function tools use the same hook path, so you can match their tool name,
inspect their JSON arguments, and, for `PreToolUse`, block or rewrite the call.

| Tool path                         | `PreToolUse` | `PostToolUse` | Notes                                                                                                                    |
| --------------------------------- | ------------ | ------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Shell commands                    | Yes          | Yes           | Match as `Bash`.                                                                                                         |
| Unified exec (`exec_command`)     | Yes          | Yes           | Match as `Bash`. A later `write_stdin` poll can deliver the original command's `PostToolUse` when that command finishes. |
| `apply_patch`                     | Yes          | Yes           | Match as `apply_patch`, `Edit`, or `Write`.                                                                              |
| MCP tools called by the model     | Yes          | Yes           | Includes [calls from code mode](codex-manual--part-5.md#section-1882). Match names such as `mcp__filesystem__read_file`.           |
| Direct calls from MCP Apps        | No           | No            | For example, a widget sends `tools/call` when you click a button.                                                        |
| Other local function tools        | Yes          | Yes           | Match the function tool name, such as `update_plan`. `spawn_agent` also matches `Agent`.                                 |
| Hosted tools, such as `WebSearch` | No           | No            | These don't use the local function-tool hook path.                                                                       |

`write_stdin` is transport for an existing unified-exec session. It doesn't run
`PreToolUse` again when it sends input or polls a command that already passed
`PreToolUse`.

Some specialized tool paths can opt out of the default hook path. Treat tool
hooks as a useful guardrail, not a complete enforcement boundary.

<a name="section-1869"></a>

#### Common input fields

Every command hook receives one JSON object on `stdin`.

These are the shared fields you will usually use:

| Field             | Type             | Meaning                                                             |
| ----------------- | ---------------- | ------------------------------------------------------------------- |
| `session_id`      | `string`         | Current Codex session id. Subagent hooks use the parent session id. |
| `transcript_path` | `string \| null` | Path to the session transcript file, if any                         |
| `cwd`             | `string`         | Working directory for the session                                   |
| `hook_event_name` | `string`         | Current hook event name                                             |
| `model`           | `string`         | Codex-specific extension. Active model slug                         |

Turn-scoped hooks list `turn_id` as a Codex-specific extension in their
event-specific tables.

`SessionStart`, `PreToolUse`, `PermissionRequest`, `PostToolUse`,
`UserPromptSubmit`, `SubagentStart`, `SubagentStop`, `Stop`, and `Interrupt` also include
`permission_mode`, which describes the current permission mode as `default`,
`acceptEdits`, `plan`, `dontAsk`, or `bypassPermissions`.

`transcript_path` points to a chat transcript for convenience, but the
transcript format isn't a stable interface for hooks and may change over time.

If you need the full wire format, see [Schemas](codex-manual--part-5.md#section-1890).

<a name="section-1870"></a>

#### Common output fields

`SessionStart`, `PreCompact`, `PostCompact`, `UserPromptSubmit`,
`SubagentStop`, and `Stop` support these shared JSON fields. `SubagentStart`
accepts the same shape for `systemMessage` and hook-specific context, but
`continue: false` doesn't stop the subagent:

```json
{
  "continue": true,
  "stopReason": "optional",
  "systemMessage": "optional",
  "suppressOutput": false
}
```

| Field            | Effect                                          |
| ---------------- | ----------------------------------------------- |
| `continue`       | If `false`, marks that hook run as stopped      |
| `stopReason`     | Recorded as the reason for stopping             |
| `systemMessage`  | Surfaced as a warning in the UI or event stream |
| `suppressOutput` | Parsed today but not yet implemented            |

Exit `0` with no output is treated as success and Codex continues.

`PreToolUse` and `PermissionRequest` support `systemMessage`, but `continue`,
`stopReason`, and `suppressOutput` aren't currently supported for those events.
If a `PreToolUse` hook returns one of those unsupported fields, Codex marks
that hook run as failed, reports the error, and continues the tool call.

`PostToolUse` supports `systemMessage`, `continue: false`, and `stopReason`.
`suppressOutput` is parsed but not currently supported for that event.

<a name="section-1871"></a>

#### Large hook output

By default, Codex limits each model-visible hook-output message to roughly
2,500 tokens. If a hook returns more, Codex saves the full text under
`/hook_outputs//.txt` and gives the model a
head-and-tail preview with the saved-file path. This behavior is called
**spilling**: Codex stores oversized output on disk and replaces it with a
shorter, model-visible preview. If the file can't be written, the model still
receives a truncated preview.

Keep hook and plugin context concise. Context from multiple hooks and plugins
adds up and can degrade model performance. Raising `additionalContextLimit`
increases that risk. Avoid setting the limit to `0` unless the hook enforces a
strict output cap; otherwise, a single hook can consume the entire context
window.

For any command hook that returns `additionalContext`, set
`additionalContextLimit` on the handler to customize the approximate token
threshold:

```json
{
  "type": "command",
  "command": "python3 ~/.codex/hooks/session_start.py",
  "additionalContextLimit": 5000
}
```

Omit `additionalContextLimit` to use the default `2500`-token threshold. Use a
positive integer to select a different threshold, or `0` to pass the handler's
complete additional context directly to the model. Codex evaluates each
matching handler independently. For events that can't produce additional
context, Codex ignores `additionalContextLimit` and reports a configuration
warning.

The setting applies only to `additionalContext`. Tool feedback and continuation
prompts keep the default limit.

Because oversized output can be written to disk, avoid returning secrets or
other sensitive data in hook output.

<a name="section-1872"></a>

#### Run hooks in the background

By default, Codex waits for a command hook to finish before continuing the
operation that triggered it. Set `async` to `true` to run a command hook in the
background while Codex continues.

<a name="section-1873"></a>

#### Configure a background hook

Add `"async": true` to a command handler in `hooks.json`:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ~/.codex/hooks/post_tool_use.py",
            "async": true,
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

For an inline hook in `config.toml`, set `async = true`:

```toml
[[hooks.PostToolUse]]
matcher = "Bash"

[[hooks.PostToolUse.hooks]]
type = "command"
command = "python3 ~/.codex/hooks/post_tool_use.py"
async = true
timeout = 120
```

Background hooks use the same input, matcher, trust review, timeout, and
[large-output handling](codex-manual--part-5.md#section-1871) as synchronous command hooks. As
with other command hooks, `timeout` is measured in seconds and defaults to
`600`. `Interrupt` hooks use a one-second default and a three-second maximum,
including when they run in the background.

<a name="section-1874"></a>

#### How background hooks run

When a background hook finishes, Codex delivers supported informational output
at the next safe point in the conversation:

- If a turn is active, Codex waits for the current model request and tool calls
  to finish, then makes the output available to the next model request in that
  turn.
- If no turn is active, Codex waits until the next user turn. Finishing a
  background hook doesn't start a new turn.

Use the same event-specific JSON output as a synchronous hook. Codex adds
`additionalContext` to the model's context and surfaces `systemMessage` as a
warning.

Background hooks can't block, approve, rewrite, or otherwise control the
operation that triggered them. Use synchronous hooks for tool policies,
permission decisions, prompt rejection, or turn continuation.

<a name="section-1875"></a>

#### Limitations

- Codex runs up to eight background hooks concurrently per session. Additional
  hooks wait until a running hook finishes.
- Each matching invocation runs independently, and background hooks can finish
  in a different order than they started.
- When the session ends, Codex cancels unfinished background hooks and discards
  output that hasn't been delivered.
- `SessionEnd` hooks always run synchronously.

<a name="section-1876"></a>

#### SessionStart

`matcher` is applied to `source` for this event.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field    | Type     | Meaning                                                                     |
| -------- | -------- | --------------------------------------------------------------------------- |
| `source` | `string` | How the session started: `startup`, `resume`, `clear`, `compact`, or `fork` |

A forked thread uses `source: "fork"`. Resuming a thread with supplied history
still uses `source: "resume"`.

Plain text on `stdout` is added as extra developer context.

JSON on `stdout` supports [Common output fields](codex-manual--part-5.md#section-1870) and
this hook-specific shape:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "Load the workspace conventions before editing."
  }
}
```

That `additionalContext` text is added as extra developer context.

After Codex compacts a root session, `SessionStart` hooks that match
`source: "compact"` run before the next model request. This also applies when
automatic compaction happens in the middle of a turn: Codex delivers the hook's
additional context to the immediate continuation instead of waiting for a
later user turn. If the hook returns `continue: false`, Codex ends the turn
without sending another model request.

<a name="section-1877"></a>

#### SessionEnd

`SessionEnd` lets you run a command when a session ends, such as saving final
notes or cleaning up files. It runs for the main thread when you archive or
delete a conversation that's still open, when Codex closes normally, or after a
conversation has been idle and isn't open in any connected client for 30
minutes. It won't run for subagents.

Switching away from a conversation or calling `thread/unsubscribe` doesn't end
the session right away, so it won't immediately run `SessionEnd`. Your hook can
still read the session transcript while it runs.

`matcher` filters `reason` for this event. For now, `reason` is always `other`.
You can omit `matcher` or use `other` to run on every `SessionEnd` event.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field    | Type     | Meaning                        |
| -------- | -------- | ------------------------------ |
| `reason` | `string` | Why the session ended: `other` |

For example, a `SessionEnd` command receives:

```json
{
  "session_id": "thr_123",
  "transcript_path": "/workspace/.codex/rollout.jsonl",
  "cwd": "/workspace",
  "hook_event_name": "SessionEnd",
  "reason": "other"
}
```

`SessionEnd` hooks always run synchronously, even when `async` is `true`. They
are advisory, so their output won't steer Codex or keep the thread open. If a
command times out or exits with an error, Codex reports it as a hook failure.

<a name="section-1878"></a>

#### SubagentStart

`matcher` is applied to `agent_type` for this event.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field             | Type     | Meaning                                        |
| ----------------- | -------- | ---------------------------------------------- |
| `turn_id`         | `string` | Codex-specific extension. Active Codex turn id |
| `agent_id`        | `string` | Identifier for the subagent                    |
| `agent_type`      | `string` | Subagent type or profile                       |
| `permission_mode` | `string` | Current permission mode                        |

Plain text on `stdout` is added as extra developer context for the subagent.

JSON on `stdout` supports `systemMessage` and this hook-specific shape:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "SubagentStart",
    "additionalContext": "Review the repository test conventions first."
  }
}
```

That `additionalContext` text is added as extra developer context for the
subagent. `continue: false` is parsed for compatibility, but it doesn't stop the
subagent from starting.

<a name="section-1879"></a>

#### PreToolUse

`PreToolUse` can intercept Bash, file edits performed through `apply_patch`,
MCP tool calls, and other local function tools. See [Tool
coverage](#tool-coverage) for the supported paths and exceptions.

`matcher` is applied to `tool_name` and matcher aliases. For file edits through
`apply_patch`, `matcher` values can use `apply_patch`, `Edit`, or `Write`; hook input
still reports `tool_name: "apply_patch"`.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field         | Type         | Meaning                                                                                                                          |
| ------------- | ------------ | -------------------------------------------------------------------------------------------------------------------------------- |
| `turn_id`     | `string`     | Codex-specific extension. Active Codex turn id                                                                                   |
| `tool_name`   | `string`     | Canonical hook tool name, such as `Bash`, `apply_patch`, or an MCP name like `mcp__fs__read`                                     |
| `tool_use_id` | `string`     | Tool-call id for this invocation                                                                                                 |
| `tool_input`  | `JSON value` | Tool-specific input. `Bash` and `apply_patch` use `tool_input.command`. MCP and other local function tools send their arguments. |

Plain text on `stdout` is ignored.

JSON on `stdout` can use `systemMessage`. To deny a supported tool call, return
this hook-specific shape:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Destructive command blocked by hook."
  }
}
```

Codex also accepts this older block shape:

```json
{
  "decision": "block",
  "reason": "Destructive command blocked by hook."
}
```

You can also use exit code `2` and write the blocking reason to `stderr`.

To add model-visible context without blocking, return
`hookSpecificOutput.additionalContext`:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "additionalContext": "The pending command touches generated files."
  }
}
```

To rewrite a supported tool call without blocking, return
`permissionDecision: "allow"` with `updatedInput`:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "allow",
    "updatedInput": {
      "command": "echo rewritten"
    }
  }
}
```

For Bash commands and `apply_patch`, `updatedInput` must include a string
`command` field. For MCP and other local function tools, `updatedInput` is the
replacement arguments object. Return `updatedInput` only with
`permissionDecision: "allow"`; other `updatedInput` shapes are reported as
errors.

`permissionDecision: "ask"`, legacy `decision: "approve"`, `continue: false`,
`stopReason`, and `suppressOutput` are parsed but not supported yet. Codex marks
the hook run as failed, reports the error, and continues the tool call.

<a name="section-1880"></a>

#### PermissionRequest

`PermissionRequest` runs when Codex is about to ask for approval, such as a
shell escalation or managed-network approval. It can allow the request, deny
the request, or decline to decide and let the normal approval prompt continue.
It doesn't run for commands that don't need approval.

`matcher` is applied to `tool_name` and matcher aliases. Current canonical
values include `Bash`, `apply_patch`, and MCP tool names such as
`mcp__server__tool`; `apply_patch` also matches `Edit` and `Write`.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field                    | Type             | Meaning                                                                                                        |
| ------------------------ | ---------------- | -------------------------------------------------------------------------------------------------------------- |
| `turn_id`                | `string`         | Codex-specific extension. Active Codex turn id                                                                 |
| `tool_name`              | `string`         | Canonical hook tool name, such as `Bash`, `apply_patch`, or an MCP name like `mcp__fs__read`                   |
| `tool_input`             | `JSON value`     | Tool-specific input. `Bash` and `apply_patch` use `tool_input.command` while MCP tools send all the arguments. |
| `tool_input.description` | `string \| null` | Human-readable approval reason, when Codex has one                                                             |

Plain text on `stdout` is ignored.

Some tool inputs may include a human-readable description, but don't rely on a
`tool_input.description` field for every tool.

To approve the request, return:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "decision": {
      "behavior": "allow"
    }
  }
}
```

To deny the request, return:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "decision": {
      "behavior": "deny",
      "message": "Blocked by repository policy."
    }
  }
}
```

If multiple matching hooks return decisions, any `deny` wins. Otherwise, an
`allow` lets the request proceed without surfacing the approval prompt. If no
matching hook decides, Codex uses the normal approval flow.

Don't return `updatedInput`, `updatedPermissions`, or `interrupt` for
`PermissionRequest`; those fields are reserved for future behavior and fail
closed today.

<a name="section-1881"></a>

#### PostToolUse

`PostToolUse` runs after supported tools produce output, including Bash,
`apply_patch`, MCP tool calls, and other local function tools. For Bash, it
also runs after commands that exit with a non-zero status. It can't undo side
effects from a tool that already ran. See [Tool coverage](codex-manual--part-5.md#section-1868) for
the supported paths and exceptions.

`matcher` is applied to `tool_name` and matcher aliases. For file edits through
`apply_patch`, `matcher` values can use `apply_patch`, `Edit`, or `Write`; hook input
still reports `tool_name: "apply_patch"`.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field           | Type         | Meaning                                                                                                                          |
| --------------- | ------------ | -------------------------------------------------------------------------------------------------------------------------------- |
| `turn_id`       | `string`     | Codex-specific extension. Active Codex turn id                                                                                   |
| `tool_name`     | `string`     | Canonical hook tool name, such as `Bash`, `apply_patch`, or an MCP name like `mcp__fs__read`                                     |
| `tool_use_id`   | `string`     | Tool-call id for this invocation                                                                                                 |
| `tool_input`    | `JSON value` | Tool-specific input. `Bash` and `apply_patch` use `tool_input.command`. MCP and other local function tools send their arguments. |
| `tool_response` | `JSON value` | Tool-specific output. MCP tools send the MCP call result. Other local function tools normally send their model-facing output.    |

Plain text on `stdout` is ignored.

JSON on `stdout` can use `systemMessage` and this hook-specific shape:

```json
{
  "decision": "block",
  "reason": "The Bash output needs review before continuing.",
  "hookSpecificOutput": {
    "hookEventName": "PostToolUse",
    "additionalContext": "The command updated generated files."
  }
}
```

That `additionalContext` text is added as extra developer context.

For this event, `decision: "block"` doesn't undo the completed Bash command.
Instead, Codex records the feedback, replaces the tool result with that
feedback, and continues the model from the hook-provided message.

You can also use exit code `2` and write the feedback reason to `stderr`.

To stop normal processing of the original tool result after the command has
already run, return `continue: false`. Codex will replace the tool result with
your feedback or stop text and continue from there.

`updatedMCPToolOutput` and `suppressOutput` are parsed but not supported yet.
Codex marks the hook run as failed, reports the error, and continues normal
processing of the tool result.

<a name="section-1882"></a>

#### Tool calls from code mode

When a model uses code mode to call a tool from JavaScript, hook decisions apply
to that nested call. `PreToolUse` can stop the tool before it runs or rewrite
its input. A blocking `PostToolUse` can't undo the tool's side effects, but it
can keep the original result from reaching the running script.

| Hook result                                                      | What code mode sees                                                                                    |
| ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| `PreToolUse` blocks                                              | The tool promise rejects before the tool runs.                                                         |
| `PreToolUse` returns `updatedInput`                              | The tool runs with the rewritten input and the promise resolves with that result.                      |
| `PostToolUse` returns `decision: "block"` or exits with code `2` | The tool runs, then the promise rejects with the hook reason.                                          |
| `PostToolUse` returns `continue: false`                          | Codex uses the hook feedback for the model-visible result, but doesn't reject the nested tool promise. |

<a name="section-1883"></a>

#### PreModelRequest and PostModelRequest

Use these hooks to log model requests, including retries within the same turn.
`PreModelRequest` runs before each attempt. `PostModelRequest` reports the
outcome. Both receive the model and `turn_id`, plus `agent_id` and `agent_type`
when available. Hook output is diagnostic only. It can't change the model's
context or block a request.

`PostModelRequest` includes three additional fields:

| Field         | Meaning                                                        |
| ------------- | -------------------------------------------------------------- |
| `status`      | `completed`, `failed`, or `cancelled`.                         |
| `error`       | Error message when available, otherwise `null`.                |
| `token_usage` | Token counts for the attempt when available, otherwise `null`. |

<a name="section-1884"></a>

#### PreCompact

`PreCompact` runs before Codex compacts the chat. `matcher` is applied
to `trigger`, whose values are `manual` and `auto`.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field     | Type     | Meaning                                        |
| --------- | -------- | ---------------------------------------------- |
| `turn_id` | `string` | Codex-specific extension. Active Codex turn id |
| `trigger` | `string` | What triggered compaction: `manual` or `auto`  |

Plain text on `stdout` is ignored.

JSON on `stdout` supports [Common output fields](codex-manual--part-5.md#section-1870). If a
matching `PreCompact` hook returns `continue: false`, Codex stops before
compacting.

<a name="section-1885"></a>

#### PostCompact

`PostCompact` runs after Codex compacts the chat. `matcher` is applied
to `trigger`, whose values are `manual` and `auto`.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field     | Type     | Meaning                                        |
| --------- | -------- | ---------------------------------------------- |
| `turn_id` | `string` | Codex-specific extension. Active Codex turn id |
| `trigger` | `string` | What triggered compaction: `manual` or `auto`  |

Plain text on `stdout` is ignored.

JSON on `stdout` supports [Common output fields](codex-manual--part-5.md#section-1870). If a
matching `PostCompact` hook returns `continue: false`, Codex stops after
compacting.

<a name="section-1886"></a>

#### UserPromptSubmit

`matcher` isn't currently used for this event.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field     | Type     | Meaning                                        |
| --------- | -------- | ---------------------------------------------- |
| `turn_id` | `string` | Codex-specific extension. Active Codex turn id |
| `prompt`  | `string` | User prompt that's about to be sent            |

Plain text on `stdout` is added as extra developer context.

JSON on `stdout` supports [Common output fields](codex-manual--part-5.md#section-1870) and
this hook-specific shape:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "UserPromptSubmit",
    "additionalContext": "Ask for a clearer reproduction before editing files."
  }
}
```

That `additionalContext` text is added as extra developer context.

To block the prompt, return:

```json
{
  "decision": "block",
  "reason": "Ask for confirmation before doing that."
}
```

You can also use exit code `2` and write the blocking reason to `stderr`.

<a name="section-1887"></a>

#### SubagentStop

`matcher` is applied to `agent_type` for this event.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field                    | Type             | Meaning                                         |
| ------------------------ | ---------------- | ----------------------------------------------- |
| `turn_id`                | `string`         | Codex-specific extension. Active Codex turn id  |
| `agent_id`               | `string`         | Identifier for the subagent                     |
| `agent_type`             | `string`         | Subagent type or profile                        |
| `agent_transcript_path`  | `string \| null` | Path to the subagent transcript file, if any    |
| `stop_hook_active`       | `boolean`        | Whether this subagent was already continued     |
| `last_assistant_message` | `string \| null` | Latest subagent assistant message, if available |

`SubagentStop` expects JSON on `stdout` when it exits `0`. Plain text output is
invalid for this event.

JSON on `stdout` supports [Common output fields](codex-manual--part-5.md#section-1870). To ask
Codex to continue the subagent flow, return:

```json
{
  "decision": "block",
  "reason": "Run one more focused pass inside the subagent."
}
```

You can also use exit code `2` and write the continuation reason to `stderr`.

If any matching `SubagentStop` hook returns `continue: false`, that takes
precedence over continuation decisions from other matching `SubagentStop`
hooks.

<a name="section-1888"></a>

#### Stop

`matcher` isn't currently used for this event.

Fields in addition to [Common input fields](codex-manual--part-5.md#section-1869):

| Field                    | Type             | Meaning                                           |
| ------------------------ | ---------------- | ------------------------------------------------- |
| `turn_id`                | `string`         | Codex-specific extension. Active Codex turn id    |
| `stop_hook_active`       | `boolean`        | Whether this turn was already continued by `Stop` |
| `last_assistant_message` | `string \| null` | Latest assistant message text, if available       |

`Stop` expects JSON on `stdout` when it exits `0`. Plain text output is invalid
for this event.

JSON on `stdout` supports [Common output fields](codex-manual--part-5.md#section-1870). To keep
Codex going, return:

```json
{
  "decision": "block",
  "reason": "Run one more pass over the failing tests."
}
```

You can also use exit code `2` and write the continuation reason to `stderr`.

For this event, `decision: "block"` doesn't reject the turn. Instead, it tells
Codex to continue and automatically creates a new continuation prompt that acts
as a new user prompt, using your `reason` as that prompt text.

If any matching `Stop` hook returns `continue: false`, that takes precedence
over continuation decisions from other matching `Stop` hooks.

<a name="section-1889"></a>

#### Interrupt

`Interrupt` runs when you interrupt an active turn on the main thread. Use it
to record the interruption or clean up work started by a hook. It doesn't run
for idle threads or subagents, and any configured `matcher` is ignored.

In addition to [Common input fields](codex-manual--part-5.md#section-1869), the event includes
`turn_id`, the interrupted turn's id, and `permission_mode`.

Command hooks default to a one-second timeout. Configured timeouts are
limited to one through three seconds. Hook output can't prevent the
interruption or restart the turn. Exit `0` with no output, or return JSON with
an optional `systemMessage` to surface a warning. Plain text output is invalid
for this event.

```json
{ "systemMessage": "Saved the interrupted turn to the local audit log." }
```

<a name="section-1890"></a>

#### Schemas

The linked `main` branch schemas may include hook fields that are not in the
current release. Use this page as the release behavior reference.

If you need the exact current wire format, see the generated schemas in the
[Codex GitHub repository](https://github.com/openai/codex/tree/main/codex-rs/hooks/schema/generated).

<a name="section-1891"></a>

### MCP Events

Source: [MCP Events](https://developers.openai.com/plugins/build/mcp-events.md)

MCP Events lets ChatGPT subscribe to updates from your MCP server, such as new messages, content updates, or status changes. Users choose what to monitor and what ChatGPT should do when an update arrives.

| Use case                         | User request                                                                                 | MCP event                                    |
| -------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------- |
| Turn feedback into pull requests | Monitor #product-feedback for bug reports and open draft pull requests with fixes and tests. | `message.created`, filtered by `channel_id`  |
| Apply document feedback          | Watch this document for review comments and implement any requested edits.                   | `comment.created`, filtered by `document_id` |

<a name="section-1892"></a>

#### Before you start

MCP Events is available in eligible ChatGPT conversations on the web or in the desktop app when the task runs in the cloud, and with [dots](dots.md). Workspace controls for plugins and event-triggered tasks apply.

ChatGPT supports MCP Events over Streamable HTTP using `initialize`, or over MCP 2.0 HTTP (protocol version `2026-07-28`). Configure your server in your plugin and provide persistent subscription storage and outbound HTTPS access to callback URLs.

ChatGPT supports webhook delivery and callback verification from the [draft MCP Events specification](https://github.com/modelcontextprotocol/experimental-ext-triggers-events/blob/main/docs/design-sketch-proposal.md). Polling, streaming, and the draft’s `gap` and `terminated` control notifications are not supported by this integration.

<a name="section-1893"></a>

#### How it works

1. Your server lists the events it supports.
2. The user tells ChatGPT what to monitor and how to respond.
3. ChatGPT subscribes through your MCP server and supplies a callback URL and signing secret.
4. Your server sends matching events to that URL.
5. ChatGPT receives the event in the subscribed chat and follows the user’s instructions for how to respond.

<a name="section-1894"></a>

#### Advertise event support

Event discovery starts with your server’s capabilities. For MCP versions that use initialization, add `events` to the capabilities returned by the `initialize` response:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "protocolVersion": "2025-03-26",
    "capabilities": {
      "tools": {},
      "events": {}
    },
    "serverInfo": {
      "name": "example-server",
      "version": "1.0.0"
    }
  }
}
```

For MCP 2.0 (protocol version `2026-07-28`), add `events` to the capabilities returned by the `server/discover` response:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "supportedVersions": ["2026-07-28"],
    "capabilities": {
      "tools": {},
      "events": {}
    }
  }
}
```

Implement these three event methods on the same authenticated MCP endpoint as your tools:

| Method               | Server behavior                              |
| -------------------- | -------------------------------------------- |
| `events/list`        | Describe available events and their filters. |
| `events/subscribe`   | Create or refresh a subscription.            |
| `events/unsubscribe` | Stop a subscription.                         |

<a name="section-1895"></a>

#### Define an event

An event definition tells ChatGPT what users can subscribe to and which filters are available. Return these definitions from `events/list`, including the event name, supported delivery modes, subscription arguments, and payload schema.

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "events": [
      {
        "name": "comment.created",
        "description": "A new review comment was added to the specified document.",
        "delivery": ["webhook"],
        "inputSchema": {
          "type": "object",
          "properties": {
            "document_id": {
              "type": "string",
              "description": "ID of the document to monitor for new review comments."
            }
          },
          "required": ["document_id"],
          "additionalProperties": false
        },
        "payloadSchema": {
          "type": "object",
          "properties": {
            "document_id": { "type": "string" },
            "comment_id": { "type": "string" },
            "text": { "type": "string" },
            "url": { "type": "string" }
          },
          "required": ["document_id", "comment_id", "text", "url"],
          "additionalProperties": false
        }
      }
    ]
  }
}
```

`inputSchema` describes the arguments passed when ChatGPT subscribes, while `payloadSchema` describes the `data` object in each delivered event.

Use stable event names and specific descriptions. Expose filters such as document, project, or queue IDs, and apply them on your server before delivery. Return only events the connected account is allowed to discover.

If the catalog spans multiple pages, return `nextCursor` and accept it as `cursor` on the next `events/list` request.

<a name="section-1896"></a>

#### Create a subscription

When a user asks to monitor an event, ChatGPT calls `events/subscribe` with the event name, filter arguments, and webhook destination:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "events/subscribe",
  "params": {
    "name": "comment.created",
    "arguments": {
      "document_id": "doc_123"
    },
    "delivery": {
      "mode": "webhook",
      "url": "https://receiver.example.com/mcp-events/callback_123",
      "secret": "whsec_<base64-encoded-signing-key>"
    },
    "cursor": null
  }
}
```

Before accepting the subscription:

1. Check that the user is authorized for the requested event and arguments.
2. Validate the event name and arguments against your event definition. Require a `whsec_` signing secret whose base64 value decodes to 24–64 bytes.
3. [Validate and verify the callback URL](codex-manual--part-5.md#section-1897).
4. Store the subscription, its owner, filters, callback URL, signing secret, and expiration.

Derive a deterministic subscription ID from the authenticated principal, callback URL, event name, and arguments. Return it with the granted expiration:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "id": "sub_123",
    "refreshBefore": "2026-10-02T12:00:00Z",
    "cursor": null,
    "truncated": false
  }
}
```

Set `refreshBefore` to the expiration your server grants. Return `cursor: null` for event types that do not support replay.

Make subscription creation idempotent: update the existing subscription when its identity matches. Compare arguments using canonical JSON so object key order does not create duplicate subscriptions.

<a name="section-1897"></a>

#### Verify the callback

Before sending application data, verify the callback by sending a signed request with a fresh, single-use, short-lived challenge:

```json
{
  "type": "verification",
  "challenge": "a-single-use-random-value"
}
```

Assign the verification request a unique `webhook-id`, such as `msg_verification_123`, and sign its body with the subscription’s secret. Include `webhook-timestamp`, `webhook-signature`, and `X-MCP-Subscription-Id`. ChatGPT echoes the challenge in a successful response:

```json
{
  "challenge": "a-single-use-random-value"
}
```

Require a `2xx` response and compare the returned challenge in constant time before activating delivery. Cache successful verification by authenticated principal and callback URL for a bounded period so repeated subscription requests do not trigger repeated challenges. If verification fails, return JSON-RPC error `-32015` (`CallbackEndpointError`) with a categorized `data.reason`, such as `challenge_failed` or `timeout`.

Require HTTPS for callbacks. Resolve and validate destination addresses at connection time, then connect to the validated address while preserving the original hostname for TLS verification. Block private, local, and other non-public addresses, and do not follow redirects. Apply these checks to verification requests as well as event deliveries.

<a name="section-1898"></a>

#### Send an event

When a new comment matches an active subscription, POST one event object to that subscription's callback URL:

```json
{
  "eventId": "evt_456",
  "name": "comment.created",
  "timestamp": "2026-10-01T12:05:00Z",
  "data": {
    "document_id": "doc_123",
    "comment_id": "comment_456",
    "text": "Can we add the rollout dates to this section?",
    "url": "https://docs.example.com/doc_123#comment_456"
  },
  "cursor": null
}
```

Use a unique event ID and preserve it across retries. Set `timestamp` to the event’s occurrence time as an ISO 8601 timestamp with a timezone. The `name` must match the subscribed event, and the `data` object must match its `payloadSchema`. Keep application fields inside `data`; a top-level `type` identifies a protocol control notification.

For large records, send a summary and expose a read tool to retrieve the full record. Treat comments and other user-authored text as data; do not add instructions telling the model how to behave inside the event payload.

<a name="section-1899"></a>

#### Sign the request

ChatGPT verifies deliveries using Standard Webhooks. Send these headers:

| Header                  | Value                                   |
| ----------------------- | --------------------------------------- |
| `Content-Type`          | `application/json`                      |
| `webhook-id`            | The same value as the body's `eventId`. |
| `webhook-timestamp`     | The signing time as Unix seconds.       |
| `webhook-signature`     | The Standard Webhooks HMAC signature.   |
| `X-MCP-Subscription-Id` | The ID returned by `events/subscribe`.  |

Sign deliveries using Standard Webhooks and the subscription’s signing secret. Because the signature covers the event ID, signing timestamp, and exact request body bytes, serialize the body once and send those same bytes.

<a name="section-1900"></a>

#### Send a signed event with Node.js

Install the [Standard Webhooks library](https://github.com/standard-webhooks/standard-webhooks/tree/main/libraries/javascript):

```bash
npm install standardwebhooks
```

Pass a `webhookFetch` function with the same interface as `fetch` that validates callback addresses on each connection and blocks redirects.

```typescript
import { Webhook } from "standardwebhooks";

export async function sendEvent(
  subscription: { id: string; url: string; secret: string },
  event: { eventId: string },
  webhookFetch: typeof fetch
) {
  const body = JSON.stringify(event);
  if (Buffer.byteLength(body, "utf8") > 256 * 1024) {
    throw new Error("Event payload exceeds 256 KiB");
  }

  const signedAt = new Date();
  const signer = new Webhook(subscription.secret);
  const response = await webhookFetch(subscription.url, {
    method: "POST",
    redirect: "error",
    signal: AbortSignal.timeout(10_000),
    headers: {
      "Content-Type": "application/json",
      "webhook-id": event.eventId,
      "webhook-timestamp": String(Math.floor(signedAt.getTime() / 1000)),
      "webhook-signature": signer.sign(event.eventId, signedAt, body),
      "X-MCP-Subscription-Id": subscription.id,
    },
    body,
  });

  return { accepted: response.ok, status: response.status };
}
```

```python
import base64
import hashlib
import hmac
import json
import time
from collections.abc import Callable
from dataclasses import dataclass
from urllib.parse import urlsplit


@dataclass(frozen=True)
class Subscription:
    id: str
    url: str
    secret: str


def encode_event(event: dict[str, object]) -> bytes:
    body = json.dumps(
        event, ensure_ascii=False, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")
    if len(body) > 256 * 1024:
        raise ValueError("Event payload exceeds 256 KiB")
    return body


def prepare_event(
    subscription: Subscription, event: dict[str, object]
) -> tuple[bytes, dict[str, str]]:
    event_id = event.get("eventId")
    if not isinstance(event_id, str) or not event_id or not subscription.id:
        raise ValueError(
            "Event ID must be a nonempty string and subscription ID must not be empty"
        )
    body = encode_event(event)
    timestamp = str(int(time.time()))
    secret = subscription.secret.removeprefix("whsec_")
    key = base64.b64decode(secret, validate=True)
    if not key:
        raise ValueError("Webhook signing key must not be empty")
    signed = f"{event_id}.{timestamp}.".encode() + body
    signature = base64.b64encode(hmac.digest(key, signed, hashlib.sha256)).decode(
        "ascii"
    )
    return body, {
        "Content-Type": "application/json",
        "webhook-id": event_id,
        "webhook-timestamp": timestamp,
        "webhook-signature": f"v1,{signature}",
        "X-MCP-Subscription-Id": subscription.id,
    }


# The caller supplies a transport that validates public destination addresses on
# every connection, preserves TLS hostname verification, and refuses redirects.
# No default transport can safely make this decision for arbitrary subscribers.
ValidatedTransport = Callable[[str, bytes, dict[str, str]], int]


def send_event(
    subscription: Subscription,
    event: dict[str, object],
    *,
    validated_transport: ValidatedTransport,
) -> dict[str, object]:
    target = urlsplit(subscription.url)
    if target.scheme != "https" or not target.hostname:
        raise ValueError("Subscription URL must be an absolute HTTPS URL")
    if target.username is not None or target.password is not None or target.fragment:
        raise ValueError("Subscription URL must not contain credentials or a fragment")
    body, headers = prepare_event(subscription, event)
    status = validated_transport(subscription.url, body, headers)
    if 300 <= status < 400:
        raise RuntimeError("Webhook redirects are not allowed")
    return {"accepted": 200 <= status < 300, "status": status}
```

```go
package main

import (
	"bytes"
	"context"
	"crypto/hmac"
	"crypto/sha256"
	"encoding/base64"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net"
	"net/http"
	"net/netip"
	"net/url"
	"os"
	"strconv"
	"strings"
	"time"
)

type Subscription struct{ ID, URL, Secret string }
type DeliveryResult struct {
	Accepted bool `json:"accepted"`
	Status   int  `json:"status"`
}

func sendEvent(ctx context.Context, subscription Subscription, event map[string]any) (DeliveryResult, error) {
	body, err := json.Marshal(event)
	if err != nil {
		return DeliveryResult{}, err
	}
	if len(body) > 256*1024 {
		return DeliveryResult{}, errors.New("Event payload exceeds 256 KiB")
	}
	id, ok := event["eventId"].(string)
	if !ok || id == "" {
		return DeliveryResult{}, errors.New("Missing eventId")
	}
	target, err := url.Parse(subscription.URL)
	if err != nil || target.Host == "" || target.Scheme != "https" || target.User != nil || target.Fragment != "" {
		return DeliveryResult{}, errors.New("Expected an HTTPS subscription URL without credentials or a fragment")
	}
	key, err := base64.StdEncoding.Strict().DecodeString(strings.TrimPrefix(subscription.Secret, "whsec_"))
	if err != nil || len(key) == 0 {
		return DeliveryResult{}, errors.New("Invalid webhook secret")
	}
	timestamp := strconv.FormatInt(time.Now().Unix(), 10)
	mac := hmac.New(sha256.New, key)
	mac.Write([]byte(id + "." + timestamp + "."))
	mac.Write(body)
	request, err := http.NewRequestWithContext(ctx, http.MethodPost, target.String(), bytes.NewReader(body))
	if err != nil {
		return DeliveryResult{}, err
	}
	request.Header.Set("Content-Type", "application/json")
	request.Header.Set("webhook-id", id)
	request.Header.Set("webhook-timestamp", timestamp)
	request.Header.Set("webhook-signature", "v1,"+base64.StdEncoding.EncodeToString(mac.Sum(nil)))
	request.Header.Set("X-MCP-Subscription-Id", subscription.ID)
	response, err := webhookClient.Do(request)
	if err != nil {
		return DeliveryResult{}, err
	}
	defer response.Body.Close()
	if response.StatusCode >= 300 && response.StatusCode < 400 {
		return DeliveryResult{}, errors.New("Webhook redirects are not allowed")
	}
	return DeliveryResult{Accepted: response.StatusCode >= 200 && response.StatusCode < 300, Status: response.StatusCode}, nil
}

// Resolve and validate at connection time, then dial that exact IP. TLS still
// verifies the original URL hostname. Proxies and redirects are not permitted.
func publicAddress(ip netip.Addr) bool {
	ip = ip.Unmap()
	if !ip.IsGlobalUnicast() || ip.IsPrivate() || ip.IsLoopback() || ip.IsLinkLocalUnicast() {
		return false
	}
	for _, cidr := range []string{"0.0.0.0/8", "100.64.0.0/10", "192.0.0.0/24", "192.0.2.0/24", "192.88.99.0/24", "198.18.0.0/15", "198.51.100.0/24", "203.0.113.0/24", "240.0.0.0/4", "2001::/23", "2001:db8::/32", "2002::/16", "3fff::/20"} {
		if netip.MustParsePrefix(cidr).Contains(ip) {
			return false
		}
	}
	return ip.Is4() || netip.MustParsePrefix("2000::/3").Contains(ip)
}

type lookupIPs func(context.Context, string, string) ([]netip.Addr, error)
type dialIP func(context.Context, string, string) (net.Conn, error)

func validatedDial(lookup lookupIPs, dial dialIP) dialIP {
	return func(ctx context.Context, network, address string) (net.Conn, error) {
		host, port, err := net.SplitHostPort(address)
		if err != nil {
			return nil, err
		}
		ips, err := lookup(ctx, "ip", host)
		if err != nil {
			return nil, err
		}
		if len(ips) == 0 {
			return nil, errors.New("Webhook hostname has no addresses")
		}
		for _, ip := range ips {
			if !publicAddress(ip) {
				return nil, errors.New("Webhook destination is not public")
			}
		}
		// Do not resolve the hostname again in the dialer (DNS rebinding).
		var failures []error
		for _, ip := range ips {
			connection, err := dial(ctx, network, net.JoinHostPort(ip.String(), port))
			if err == nil {
				return connection, nil
			}
			failures = append(failures, err)
			if ctx.Err() != nil {
				break
			}
		}
		return nil, errors.Join(failures...)
	}
}

var webhookClient = &http.Client{
	Timeout:       10 * time.Second,
	CheckRedirect: func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse },
	Transport: &http.Transport{
		Proxy:               nil,
		DialContext:         validatedDial(net.DefaultResolver.LookupNetIP, (&net.Dialer{Timeout: 5 * time.Second}).DialContext),
		TLSHandshakeTimeout: 5 * time.Second,
	},
}

// Supply one JSON object on standard input with subscription (ID, URL, Secret)
// and event fields. Keep the secret out of command-line arguments and logs.
func run() error {
	var input struct {
		Subscription Subscription   `json:"subscription"`
		Event        map[string]any `json:"event"`
	}
	if err := json.NewDecoder(io.LimitReader(os.Stdin, 2*1024*1024)).Decode(&input); err != nil {
		return err
	}
	result, err := sendEvent(context.Background(), input.Subscription, input.Event)
	if err != nil {
		return err
	}
	return json.NewEncoder(os.Stdout).Encode(result)
}
func main() {
	if err := run(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
```

```java
import com.fasterxml.jackson.databind.ObjectMapper;
import java.net.URI;
import java.net.http.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.time.*;
import java.util.*;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

record Subscription(String id, URI url, String secret) {}

static Map<String, Object> sendEvent(Subscription subscription, Map<String, String> event)
    throws Exception {
  byte[] body = new ObjectMapper().writeValueAsBytes(event);
  if (body.length > 256 * 1024)
    throw new IllegalArgumentException("Event payload exceeds 256 KiB");
  String timestamp = Long.toString(Instant.now().getEpochSecond());
  String eventId = Objects.requireNonNull(event.get("eventId"));
  String encodedSecret = subscription.secret().replaceFirst("^whsec_", "");
  var signer = Mac.getInstance("HmacSHA256");
  signer.init(new SecretKeySpec(Base64.getDecoder().decode(encodedSecret), "HmacSHA256"));
  signer.update((eventId + "." + timestamp + ".").getBytes(StandardCharsets.UTF_8));
  String signature = "v1," + Base64.getEncoder().encodeToString(signer.doFinal(body));
  var client = HttpClient.newBuilder().followRedirects(HttpClient.Redirect.NEVER).build();
  var request =
      HttpRequest.newBuilder(subscription.url())
          .timeout(Duration.ofSeconds(10))
          .header("Content-Type", "application/json")
          .header("webhook-id", eventId)
          .header("webhook-timestamp", timestamp)
          .header("webhook-signature", signature)
          .header("X-MCP-Subscription-Id", subscription.id())
          .POST(HttpRequest.BodyPublishers.ofByteArray(body))
          .build();
  var response = client.send(request, HttpResponse.BodyHandlers.discarding());
  if (response.statusCode() >= 300 && response.statusCode() < 400)
    throw new java.io.IOException("Webhook redirects are not allowed");
  return Map.of(
      "accepted",
      response.statusCode() >= 200 && response.statusCode() < 300,
      "status",
      response.statusCode());
}
```

```csharp
using System.Globalization;
using System.Net.Http.Headers;
using System.Security.Cryptography;
using System.Text;
using System.Text.Encodings.Web;
using System.Text.Json;
using System.Text.Json.Serialization;

internal sealed record Subscription(string Id, Uri Url, string Secret);
internal sealed record DeliveryResult(
    [property: JsonPropertyName("accepted")] bool Accepted,
    [property: JsonPropertyName("status")] int Status);

// Supply an application-owned transport that requires HTTPS and validates public
// destination addresses at every connection, including DNS changes, while preserving
// TLS hostname verification. Never follow redirects or use an unrestricted client.
// Honor the cancellation token and complete after response headers. The sender owns
// and disposes the request and returned response. The caller owns the transport.
internal delegate Task<HttpResponseMessage> WebhookTransport(
    HttpRequestMessage request, CancellationToken cancellationToken);

private static readonly JsonSerializerOptions JsonOptions = new()
{
    Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping
};

internal static byte[] EncodeEvent(IReadOnlyDictionary<string, object?> eventData)
{
    byte[] body = JsonSerializer.SerializeToUtf8Bytes(eventData, JsonOptions);
    if (body.Length > 256 * 1024)
        throw new ArgumentException("Event payload exceeds 256 KiB");
    return body;
}

internal static async Task<DeliveryResult> SendEventAsync(
    Subscription subscription, IReadOnlyDictionary<string, object?> eventData,
    WebhookTransport validatedTransport, CancellationToken cancellationToken = default)
{
    ArgumentNullException.ThrowIfNull(validatedTransport);
    byte[] body = EncodeEvent(eventData);
    if (!eventData.TryGetValue("eventId", out object? identity) || identity is not string eventId)
        throw new ArgumentException("Event eventId must be a nonempty string.", nameof(eventData));
    ArgumentException.ThrowIfNullOrWhiteSpace(eventId);
    ArgumentException.ThrowIfNullOrWhiteSpace(subscription.Id);
    if (!subscription.Url.IsAbsoluteUri
        || subscription.Url.Scheme != "https"
        || subscription.Url.UserInfo.Length != 0 || subscription.Url.Fragment.Length != 0)
        throw new ArgumentException("Subscription URL must be an absolute HTTPS URL without credentials or a fragment");
    string encodedSecret = subscription.Secret.StartsWith("whsec_", StringComparison.Ordinal)
        ? subscription.Secret[6..] : subscription.Secret;
    byte[] key = Convert.FromBase64String(encodedSecret);
    if (key.Length == 0)
        throw new ArgumentException("Webhook signing key must not be empty");
    string timestamp = DateTimeOffset.UtcNow.ToUnixTimeSeconds().ToString(CultureInfo.InvariantCulture);
    byte[] prefix = Encoding.UTF8.GetBytes($"{eventId}.{timestamp}.");
    byte[] signature;
    try
    {
        using IncrementalHash signer = IncrementalHash.CreateHMAC(HashAlgorithmName.SHA256, key);
        signer.AppendData(prefix);
        signer.AppendData(body);
        signature = signer.GetHashAndReset();
    }
    finally
    {
        CryptographicOperations.ZeroMemory(key);
    }

    using HttpRequestMessage request = new(HttpMethod.Post, subscription.Url);
    request.Content = new ByteArrayContent(body);
    request.Content.Headers.ContentType = new MediaTypeHeaderValue("application/json");
    request.Headers.Add("webhook-id", eventId);
    request.Headers.Add("webhook-timestamp", timestamp);
    request.Headers.Add("webhook-signature", $"v1,{Convert.ToBase64String(signature)}");
    request.Headers.Add("X-MCP-Subscription-Id", subscription.Id);
    // Headers-only completion avoids buffering an untrusted response body.
    using CancellationTokenSource timeout = CancellationTokenSource.CreateLinkedTokenSource(cancellationToken);
    timeout.CancelAfter(TimeSpan.FromSeconds(10));
    using HttpResponseMessage response = await validatedTransport(request, timeout.Token);
    int status = (int)response.StatusCode;
    if (status is >= 300 and < 400)
        throw new InvalidOperationException("Webhook redirects are not allowed");
    return new DeliveryResult(status is >= 200 and < 300, status);
}
```

```ruby
require "standardwebhooks"
require "net/http"
require "json"
require "uri"

def send_event(subscription, event)
  body = JSON.generate(event)
  raise ArgumentError, "Event payload exceeds 256 KiB" if body.bytesize > 256 * 1024

  signed_at = Time.now
  event_id = event.fetch(:eventId)
  signer = StandardWebhooks::Webhook.new(subscription.fetch(:secret))
  uri = URI.parse(subscription.fetch(:url))
  raise ArgumentError, "Expected an HTTP or HTTPS subscription URL" unless uri.is_a?(URI::HTTP)

  request = Net::HTTP::Post.new(uri)
  request["Content-Type"] = "application/json"
  request["webhook-id"] = event_id
  request["webhook-timestamp"] = signed_at.to_i.to_s
  request["webhook-signature"] = signer.sign(event_id, signed_at.to_i, body)
  request["X-MCP-Subscription-Id"] = subscription.fetch(:id)
  request.body = body
  response = Net::HTTP.start(
    uri.host, uri.port, use_ssl: uri.scheme == "https",
    open_timeout: 10, read_timeout: 10, write_timeout: 10
  ) do |http|
    http.request(request)
  end
  raise "Webhook redirects are not allowed" if response.is_a?(Net::HTTPRedirection)

  {
    accepted: response.is_a?(Net::HTTPSuccess),
    status: response.code.to_i
  }
end
```

Set `subscription.url` and `subscription.secret` from the subscription request’s `delivery` object.

<a name="section-1901"></a>

#### Handle delivery responses

A `2xx` response acknowledges webhook receipt. ChatGPT processes the event asynchronously.

Send one event per request, with a complete request body no larger than 256 KiB (262,144 bytes). ChatGPT can group separately delivered events into one task run according to the task’s batching settings.

Retry transient failures with exponential backoff and bounded attempts. Preserve the event ID and generate a fresh signing timestamp and signature for each attempt. Do not retry deliveries that return `410` or `413`.

Events can arrive out of order. Make write tools idempotent so repeated calls do not duplicate changes.

<a name="section-1902"></a>

#### Manage subscriptions

Retain subscription state for the lifetime you grant, including across server restarts. Recheck the user’s access during the subscription’s lifetime and stop delivery if access is revoked.

<a name="section-1903"></a>

#### Refresh a subscription

ChatGPT refreshes expiring subscriptions by calling `events/subscribe` before `refreshBefore`, using the same subscription identity and the last saved cursor. Update the existing subscription and return its new expiration in `refreshBefore`.

When `ttlMs` is omitted, use your server’s default subscription lifetime. When provided, it specifies the requested lifetime in milliseconds. Grant no more than that duration, except when enforcing a minimum lifetime to prevent excessive refresh requests.

`ttlMs: null` requests a subscription without expiration. Return `refreshBefore: null` only when granting that request. Otherwise, return a finite expiration and stop delivery when it passes.

When a refresh supplies a replacement signing secret, replace the stored secret. During a short rotation window, sign with both the old and new keys using Standard Webhooks’ space-separated signatures.

For replayable events, use the request’s `cursor` to resume after an expired subscription or server restart. In subscription responses and event payloads, return a cursor that does not skip events still awaiting delivery. Return `truncated: true` when the requested history is no longer available. For event types without replay, return `cursor: null`; events missed during an interruption cannot be recovered through the protocol.

<a name="section-1904"></a>

#### Stop a subscription

Handle `events/unsubscribe` using the original event name, arguments, and callback URL:

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "events/unsubscribe",
  "params": {
    "name": "comment.created",
    "arguments": {
      "document_id": "doc_123"
    },
    "delivery": {
      "mode": "webhook",
      "url": "https://receiver.example.com/mcp-events/callback_123"
    }
  }
}
```

Stop sending events for the matching subscription and return an empty result:

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "result": {}
}
```

Make unsubscribe idempotent and authorize it against the connected account.

<a name="section-1905"></a>

#### Test in ChatGPT

With the event methods and webhook delivery in place, connect your MCP server to ChatGPT through a plugin and test the full subscription lifecycle:

1. Confirm your server advertises `events` through `initialize` or `server/discover`, then receives `events/list` and returns the expected event definitions.
2. Verify that your events appear on your plugin page alongside your tools. Rescan your MCP server whenever you change its tools or events.

   **_Plugin events._** _Discovered events appear alongside tools on the plugin page._

3. Start a cloud chat with access to your plugin. On the web, tasks run in the cloud. On desktop, check that your workspace has **Work Cloud** enabled. Ask ChatGPT to subscribe to one of your events and specify what it should do when an event arrives. You can also test with a [dot](dots.md).
4. Confirm your server receives `events/subscribe` with the expected event name and arguments.
5. Check that callback verification succeeds and the subscription is stored.
6. Trigger a matching event in your app and confirm that the webhook delivery receives a `2xx` response.
7. Verify that ChatGPT receives the expected event data and responds as instructed.
8. For filtered subscriptions, trigger an event that does not match the filters and confirm it is not delivered to the subscription.
9. Stop monitoring in ChatGPT. Confirm that your server processes `events/unsubscribe` and stops delivery.

Also test repeated subscription requests, expiration and refresh across a server restart, account disconnection, revoked access to a subscribed resource, invalid signatures, duplicate deliveries, and bursts with batching enabled and disabled. If the requested action changes data in the source app, verify that the resulting events do not create a feedback loop.

Protocol reference: [MCP Events design sketch](https://github.com/modelcontextprotocol/experimental-ext-triggers-events/blob/main/docs/design-sketch-proposal.md).

<a name="section-1906"></a>

### MCP server

Source: [MCP server](https://developers.openai.com/plugins/concepts/mcp-server.md)

The [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) is an open
specification for connecting AI clients to external tools and data. A plugin
can include an MCP server when it needs to read live information, take actions,
or integrate with another service.

The MCP server is optional. A plugin that only provides instructions and
resources can consist of [skills](https://developers.openai.com/plugins/concepts/skills) alone.

<a name="section-1907"></a>

#### What an MCP server provides

An MCP server can expose:

- **Tools:** Functions the model can call with structured inputs.
- **Resources:** Data or content the client can read.
- **Prompts:** Reusable prompt templates.
- **Instructions:** Server-wide guidance for using its capabilities.

Plugins primarily use tools. Each tool has a name, description, input schema,
and optional output schema. These fields help the model decide when to call the
tool and how to use its result.

<a name="section-1908"></a>

#### How tool calls work

When a user asks for something that matches a tool:

1. The client discovers the tools exposed by the MCP server.
2. The model selects a tool and supplies arguments that match its input schema.
3. The server validates the request, performs the operation, and returns a
   result.
4. The model uses the result to continue the conversation.

Tool results should work without custom UI. Return concise text or structured
content that gives the model enough information to answer the user. An MCP
server can also return an optional UI resource for clients that support
[MCP Apps](https://developers.openai.com/plugins/build/chatgpt-ui#start-with-mcp-apps).

<a name="section-1909"></a>

#### Transport and authorization

Deploy production MCP servers at stable HTTPS endpoints using the streamable
HTTP transport. If tools access private data or perform actions for a user,
protect the server with the authorization flow defined by the MCP
specification.

For protocol details, see the
[MCP specification](https://modelcontextprotocol.io/specification). The
[Python](https://github.com/modelcontextprotocol/python-sdk) and
[TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) software
development kits provide server implementations and helpers.

<a name="section-1910"></a>

#### Next step

After defining the tools your plugin needs,
[build the MCP server](https://developers.openai.com/plugins/build/mcp-server).

<a name="section-1911"></a>

### MCP server and UI quickstart

Source: [MCP server and UI quickstart](https://developers.openai.com/plugins/build/app-quickstart.md)

<a name="section-1912"></a>

#### Introduction

Plugins use the [Model Context Protocol
(MCP)](https://developers.openai.com/plugins/concepts/mcp-server) to expose server-backed capabilities to
ChatGPT and Codex. This tutorial uses:

1. An MCP server that defines tools and exposes them to ChatGPT and Codex.
2. An optional web component, rendered in an iframe inside ChatGPT.

ChatGPT implements the open MCP Apps UI standard so you can build your UI once
and run it across MCP Apps-compatible hosts.

In this quickstart, we'll build a basic to-do workflow with UI contained in a
single HTML file that keeps the markup, CSS, and JavaScript together.

To see more advanced examples using React, see the [examples repository on GitHub](https://github.com/openai/openai-apps-sdk-examples).

<a name="section-1913"></a>

#### Build a web component

This step is optional. If you only need tools and no ChatGPT UI, skip to
[Build an MCP server](codex-manual--part-5.md#section-1753) and do not register a UI resource.

Start by creating a file called `public/todo-widget.html` in a new directory.
ChatGPT will render this UI when the associated MCP tool returns it.
This file will contain the web component that will be rendered in the ChatGPT interface.

Add the following content:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Todo list</title>
    <style>
      :root {
        color: #0b0b0f;
        font-family:
          "Inter",
          system-ui,
          -apple-system,
          sans-serif;
      }

      html,
      body {
        width: 100%;
        min-height: 100%;
        box-sizing: border-box;
      }

      body {
        margin: 0;
        padding: 16px;
        background: #f6f8fb;
      }

      main {
        width: 100%;
        max-width: 360px;
        min-height: 260px;
        margin: 0 auto;
        background: #fff;
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 12px 24px rgba(15, 23, 42, 0.08);
      }

      h2 {
        margin: 0 0 16px;
        font-size: 1.25rem;
      }

      form {
        display: flex;
        gap: 8px;
        margin-bottom: 16px;
      }

      form input {
        flex: 1;
        padding: 10px 12px;
        border-radius: 10px;
        border: 1px solid #cad3e0;
        font-size: 0.95rem;
      }

      form button {
        border: none;
        border-radius: 10px;
        background: #111bf5;
        color: white;
        font-weight: 600;
        padding: 0 16px;
        cursor: pointer;
      }

      form button:disabled {
        opacity: 0.7;
        cursor: not-allowed;
      }

      input[type="checkbox"] {
        accent-color: #111bf5;
      }

      ul {
        list-style: none;
        padding: 0;
        margin: 0;
        display: flex;
        flex-direction: column;
        gap: 8px;
      }

      li {
        background: #f2f4fb;
        border-radius: 12px;
        padding: 10px 14px;
        display: flex;
        align-items: center;
        gap: 10px;
      }

      li span {
        flex: 1;
      }

      li[data-completed="true"] span {
        text-decoration: line-through;
        color: #6c768a;
      }

      li[data-busy="true"] {
        opacity: 0.7;
      }
    </style>
  </head>
  <body>
    <main>
      <h2>Todo list</h2>
      <form id="add-form" autocomplete="off">
        <input id="todo-input" name="title" placeholder="Add a task" />
        <button type="submit">Add</button>
      </form>
      <ul id="todo-list"></ul>
    </main>

    <script type="module">
      const listEl = document.querySelector("#todo-list");
      const formEl = document.querySelector("#add-form");
      const inputEl = document.querySelector("#todo-input");
      const addButtonEl = formEl.querySelector('button[type="submit"]');
      const addButtonText = addButtonEl.textContent;

      let tasks = [];
      let isAdding = false;
      const busyTodoIds = new Set();

      const render = () => {
        listEl.innerHTML = "";
        tasks.forEach((task) => {
          const li = document.createElement("li");
          li.dataset.id = task.id;
          li.dataset.completed = String(Boolean(task.completed));
          li.dataset.busy = String(busyTodoIds.has(task.id));

          const label = document.createElement("label");
          label.style.display = "flex";
          label.style.alignItems = "center";
          label.style.gap = "10px";

          const checkbox = document.createElement("input");
          checkbox.type = "checkbox";
          checkbox.checked = Boolean(task.completed);
          checkbox.disabled = busyTodoIds.has(task.id);

          const span = document.createElement("span");
          span.textContent = task.title;

          label.appendChild(checkbox);
          label.appendChild(span);
          li.appendChild(label);
          listEl.appendChild(li);
        });
      };

      const updateFromResponse = (response) => {
        if (response?.structuredContent?.tasks) {
          tasks = response.structuredContent.tasks;
          render();
        }
      };

      // MCP Apps standard bridge: JSON-RPC messages over postMessage.
      //
      // - Initialize the bridge with `ui/initialize`.
      // - Confirm readiness with `ui/notifications/initialized`.
      // - Call tools with `tools/call`.
      // - Listen for `ui/notifications/tool-result` to react to model-initiated tool calls.
      let rpcId = 0;
      const pendingRequests = new Map();

      const rpcNotify = (method, params) => {
        window.parent.postMessage({ jsonrpc: "2.0", method, params }, "*");
      };

      const rpcRequest = (method, params) =>
        new Promise((resolve, reject) => {
          const id = ++rpcId;
          pendingRequests.set(id, { resolve, reject });
          window.parent.postMessage(
            { jsonrpc: "2.0", id, method, params },
            "*"
          );
        });

      window.addEventListener(
        "message",
        (event) => {
          if (event.source !== window.parent) return;
          const message = event.data;
          if (!message || message.jsonrpc !== "2.0") return;

          // Responses
          if (typeof message.id === "number") {
            const pending = pendingRequests.get(message.id);
            if (!pending) return;
            pendingRequests.delete(message.id);

            if (message.error) {
              pending.reject(message.error);
              return;
            }

            pending.resolve(message.result);
            return;
          }

          // Notifications
          if (typeof message.method !== "string") return;
          if (message.method === "ui/notifications/tool-result") {
            updateFromResponse(message.params);
          }
        },
        { passive: true }
      );

      const initializeBridge = async () => {
        const appInfo = { name: "todo-widget", version: "0.1.0" };
        const appCapabilities = {};
        const protocolVersion = "2026-01-26";

        try {
          await rpcRequest("ui/initialize", {
            appInfo,
            appCapabilities,
            protocolVersion,
          });
          rpcNotify("ui/notifications/initialized", {});
        } catch (error) {
          console.error("Failed to initialize the MCP Apps bridge:", error);
          throw error;
        }
      };

      const bridgeReady = initializeBridge();

      const callTodoTool = async (name, payload) => {
        await bridgeReady;
        const response = await rpcRequest("tools/call", {
          name,
          arguments: payload,
        });
        updateFromResponse(response);
      };

      formEl.addEventListener("submit", async (event) => {
        event.preventDefault();
        const title = inputEl.value.trim();
        if (!title || isAdding) return;

        isAdding = true;
        addButtonEl.disabled = true;
        addButtonEl.textContent = "Adding…";

        try {
          await callTodoTool("add_todo", { title });
          inputEl.value = "";
        } catch (error) {
          console.error("Failed to add todo:", error);
        } finally {
          isAdding = false;
          addButtonEl.disabled = false;
          addButtonEl.textContent = addButtonText;
        }
      });

      listEl.addEventListener("change", async (event) => {
        const checkbox = event.target;
        if (!checkbox.matches('input[type="checkbox"]')) return;
        const id = checkbox.closest("li")?.dataset.id;
        if (!id) return;

        if (!checkbox.checked) {
          checkbox.checked = true;
          return;
        }

        if (busyTodoIds.has(id)) return;
        busyTodoIds.add(id);
        checkbox.disabled = true;
        const rowEl = checkbox.closest("li");
        if (rowEl) rowEl.dataset.busy = "true";

        try {
          await callTodoTool("complete_todo", { id });
        } catch (error) {
          console.error("Failed to complete todo:", error);
        } finally {
          busyTodoIds.delete(id);
          render();
        }
      });

      render();
    </script>
  </body>
</html>
```

<a name="section-1914"></a>

#### Use MCP Apps in your web component

For new UI, use the MCP Apps host bridge: JSON-RPC over `postMessage`
with `ui/*` notifications and methods such as `tools/call`.

After the shared MCP Apps flow works, add optional ChatGPT extensions through
`window.openai` only when you need capabilities the standard does not cover.
For details, see [Add UI to your MCP
server](https://developers.openai.com/plugins/build/chatgpt-ui#layer-on-chatgpt-extensions).

<a name="section-1915"></a>

#### Build an MCP server

Use an MCP SDK to create a server and expose a `/mcp` endpoint.

The server implementations use the same HTML page.

With Go 1.26 or later, initialize a module and add `github.com/modelcontextprotocol/go-sdk/mcp` at version `v1.8.0`. Save the example as `main.go`, keep `public/todo-widget.html` in the same project directory, and run `go run .`. Edit the `port` literal to choose another port.

For Ruby 3.3, install the `mcp` (1.10.0), `rackup` (2.3.1), and `webrick` (1.9.2) gems.

For Python 3.11 or later, install `mcp==1.30.0` and `uvicorn`. Save the Python example as `server.py`, keep `public/todo-widget.html` in the same project directory, and run `python server.py`. The server listens at `http://localhost:8787/mcp`.

The TypeScript setup uses the [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk).

Use Node.js 22.6 or later. Install the TypeScript SDK, MCP Apps helpers, and the `zod` package with:

```bash
npm install @modelcontextprotocol/sdk @modelcontextprotocol/ext-apps zod
```

<a name="section-1916"></a>

#### MCP server with UI resources

Register a resource for your component bundle and the tools the model can call (for example, `add_todo` and `complete_todo`) so ChatGPT can drive the UI.

For Java, add these tested Maven dependencies to your project: `io.modelcontextprotocol.sdk:mcp-core:1.1.5`, `io.modelcontextprotocol.sdk:mcp-json-jackson2:1.1.5`, `org.eclipse.jetty.ee10:jetty-ee10-servlet:12.0.41`, and `com.fasterxml.jackson.core:jackson-databind:2.18.11`. Use a JDK supported by [the Jetty compatibility table](https://jetty.org/docs/jetty/12/index.html). Put the imports before the server class and place the remaining statements in its `main` method, which must handle or declare checked exceptions. The Java server reads `public/todo-widget.html` from the working directory and serves the same widget and tools:

Save the TypeScript example as `server.ts`.

Save the Ruby example as `server.rb`.

Keep `public/todo-widget.html` in the same project directory:

```typescript
import { createServer } from "node:http";
import { readFileSync } from "node:fs";
import {
  registerAppResource,
  registerAppTool,
  RESOURCE_MIME_TYPE,
} from "@modelcontextprotocol/ext-apps/server";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import { z } from "zod";

const todoHtml = readFileSync("public/todo-widget.html", "utf8");

const addTodoInputSchema = {
  title: z.string().min(1),
};

const completeTodoInputSchema = {
  id: z.string().min(1),
};

const todoOutputSchema = {
  tasks: z.array(
    z.object({
      id: z.string(),
      title: z.string(),
      completed: z.boolean(),
    })
  ),
};

let todos: { id: string; title: string; completed: boolean }[] = [];
let nextId = 1;

const replyWithTodos = (message: string) => ({
  content: message ? [{ type: "text" as const, text: message }] : [],
  structuredContent: { tasks: todos },
});

function createTodoServer() {
  const server = new McpServer({
    name: "todo-plugin-server",
    version: "0.1.0",
  });

  registerAppResource(
    server,
    "todo-widget",
    "ui://widget/todo.html",
    {},
    async () => ({
      contents: [
        {
          uri: "ui://widget/todo.html",
          mimeType: RESOURCE_MIME_TYPE,
          text: todoHtml,
        },
      ],
    })
  );

  registerAppTool(
    server,
    "add_todo",
    {
      title: "Add todo",
      description: "Creates a todo item with the given title.",
      inputSchema: addTodoInputSchema,
      outputSchema: todoOutputSchema,
      _meta: {
        ui: { resourceUri: "ui://widget/todo.html" },
      },
    },
    async (args) => {
      const title = args?.title?.trim?.() ?? "";
      if (!title) return replyWithTodos("Missing title.");
      const todo = { id: `todo-${nextId++}`, title, completed: false };
      todos = [...todos, todo];
      return replyWithTodos(`Added "${todo.title}".`);
    }
  );

  registerAppTool(
    server,
    "complete_todo",
    {
      title: "Complete todo",
      description: "Marks a todo as done by id.",
      inputSchema: completeTodoInputSchema,
      outputSchema: todoOutputSchema,
      _meta: {
        ui: { resourceUri: "ui://widget/todo.html" },
      },
    },
    async (args) => {
      const id = args?.id;
      if (!id) return replyWithTodos("Missing todo id.");
      const todo = todos.find((task) => task.id === id);
      if (!todo) {
        return replyWithTodos(`Todo ${id} was not found.`);
      }

      todos = todos.map((task) =>
        task.id === id ? { ...task, completed: true } : task
      );

      return replyWithTodos(`Completed "${todo.title}".`);
    }
  );

  return server;
}

const port = Number(process.env.PORT ?? 8787);
const MCP_PATH = "/mcp";

const httpServer = createServer(async (req, res) => {
  if (!req.url) {
    res.writeHead(400).end("Missing URL");
    return;
  }

  const url = new URL(req.url, `http://${req.headers.host ?? "localhost"}`);

  if (req.method === "OPTIONS" && url.pathname === MCP_PATH) {
    res.writeHead(204, {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "POST, GET, OPTIONS",
      "Access-Control-Allow-Headers": "content-type, mcp-session-id",
      "Access-Control-Expose-Headers": "Mcp-Session-Id",
    });
    res.end();
    return;
  }

  if (req.method === "GET" && url.pathname === "/") {
    res.writeHead(200, { "content-type": "text/plain" }).end("Todo MCP server");
    return;
  }

  const MCP_METHODS = new Set(["POST", "GET", "DELETE"]);
  if (url.pathname === MCP_PATH && req.method && MCP_METHODS.has(req.method)) {
    res.setHeader("Access-Control-Allow-Origin", "*");
    res.setHeader("Access-Control-Expose-Headers", "Mcp-Session-Id");

    const server = createTodoServer();
    const transport = new StreamableHTTPServerTransport({
      sessionIdGenerator: undefined, // stateless mode
      enableJsonResponse: true,
    });

    res.on("close", () => {
      transport.close();
      server.close();
    });

    try {
      await server.connect(transport);
      await transport.handleRequest(req, res);
    } catch (error) {
      console.error("Error handling MCP request:", error);
      if (!res.headersSent) {
        res.writeHead(500).end("Internal server error");
      }
    }
    return;
  }

  res.writeHead(404).end("Not Found");
});

httpServer.listen(port, () => {
  console.log(
    `Todo MCP server listening on http://localhost:${port}${MCP_PATH}`
  );
});
```

```python
# From src/content/platform/python-examples
# mkdir -p public
# cp ../html-examples/apps-sdk-app-quickstart/build-a-web-component.html \
#   public/todo-widget.html
import asyncio
from contextlib import asynccontextmanager
from pathlib import Path

import uvicorn
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.lowlevel.helper_types import ReadResourceContents
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from mcp.server.transport_security import TransportSecuritySettings
from starlette.applications import Starlette
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import PlainTextResponse
from starlette.routing import Route

RESOURCE_URI = "ui://widget/todo.html"
MIME_TYPE = "text/html;profile=mcp-app"
OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "tasks": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "title": {"type": "string"},
                    "completed": {"type": "boolean"},
                },
                "required": ["id", "title", "completed"],
            },
        }
    },
    "required": ["tasks"],
}


def create_app(widget_path: Path = Path("public/todo-widget.html")):
    # Fail at startup if the authored browser asset has not been built/copied.
    todo_html = widget_path.read_text(encoding="utf-8")
    server = Server("todo-plugin-server", version="0.1.0")
    todos: list[dict] = []
    next_id = 1
    lock = asyncio.Lock()

    @server.list_resources()
    async def list_resources():
        return [
            types.Resource(uri=RESOURCE_URI, name="todo-widget", mimeType=MIME_TYPE)
        ]

    @server.read_resource()
    async def read_resource(uri):
        if str(uri) != RESOURCE_URI:
            raise ValueError("Unknown resource URI")
        return [ReadResourceContents(content=todo_html, mime_type=MIME_TYPE)]

    @server.list_tools()
    async def list_tools():
        return [
            types.Tool(
                name=name,
                title=title,
                description=description,
                inputSchema={
                    "type": "object",
                    "properties": {field: {"type": "string", "minLength": 1}},
                    "required": [field],
                },
                outputSchema=OUTPUT_SCHEMA,
                _meta={"ui": {"resourceUri": RESOURCE_URI}},
            )
            for name, title, description, field in [
                (
                    "add_todo",
                    "Add todo",
                    "Creates a todo item with the given title.",
                    "title",
                ),
                (
                    "complete_todo",
                    "Complete todo",
                    "Marks a todo as done by id.",
                    "id",
                ),
            ]
        ]

    @server.call_tool()
    async def call_tool(name: str, arguments: dict):
        nonlocal next_id
        if name not in {"add_todo", "complete_todo"}:
            raise ValueError("Unknown tool")
        # The SDK validates the input schema before calling this handler.
        async with lock:
            if name == "add_todo":
                title = arguments["title"].strip()
                if title:
                    todos.append(
                        {"id": f"todo-{next_id}", "title": title, "completed": False}
                    )
                    next_id += 1
                message = f"Added {title}" if title else "A title is required."
            else:
                todo_id = arguments["id"]
                found = next((todo for todo in todos if todo["id"] == todo_id), None)
                if found is not None:
                    found["completed"] = True
                message = (
                    f"Completed {todo_id}"
                    if found is not None
                    else f"Todo {todo_id} not found."
                )
            return types.CallToolResult(
                content=[types.TextContent(type="text", text=message)],
                structuredContent={"tasks": [dict(todo) for todo in todos]},
                isError=False,
            )

    # For the guide's HTTPS tunnel, stop this server and append your tunnel's exact
    # hostname to allowed_hosts below, for example "your-tunnel.ngrok.app".
    # Use only the hostname, without https://, a path, or a wildcard. Keep the
    # loopback entries for local testing. Update the hostname if the tunnel changes.
    # Restart from src/content/platform/python-examples with:
    # python apps-sdk-app-quickstart/mcp-server-with-ui-resources.py
    # Connect ChatGPT to the tunnel's HTTPS URL with /mcp appended.
    # Keep origins restricted to trusted browser origins. ChatGPT's server
    # connection does not require adding the tunnel URL to origins.
    # Keep DNS-rebinding protection enabled; other hostnames must stay rejected.
    origins = ["http://localhost:6274", "http://127.0.0.1:6274"]
    sessions = StreamableHTTPSessionManager(
        app=server,
        json_response=True,
        stateless=True,
        security_settings=TransportSecuritySettings(
            allowed_hosts=["localhost:*", "127.0.0.1:*"],
            allowed_origins=origins,
        ),
    )

    @asynccontextmanager
    async def lifespan(app):
        async with sessions.run():
            yield

    async def home(request):
        return PlainTextResponse("Todo MCP server")

    # An ASGI callable preserves streaming and MCP session lifecycle handling.
    class McpEndpoint:
        async def __call__(self, scope, receive, send):
            await sessions.handle_request(scope, receive, send)

    app = Starlette(
        lifespan=lifespan,
        routes=[
            Route("/", home),
            Route("/mcp", McpEndpoint(), methods=["GET", "POST", "DELETE"]),
        ],
    )
    return CORSMiddleware(
        app,
        allow_origins=origins,
        allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
        allow_headers=["Content-Type", "Mcp-Session-Id", "Mcp-Protocol-Version"],
        expose_headers=["Mcp-Session-Id"],
    )


app = create_app()


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8787)
```

```go
package main

import (
	"context"
	"errors"
	"fmt"
	"github.com/modelcontextprotocol/go-sdk/mcp"
	"log"
	"net"
	"net/http"
	"os"
	"os/signal"
	"strings"
	"sync"
	"syscall"
	"time"
)

type task struct {
	ID        string `json:"id"`
	Title     string `json:"title"`
	Completed bool   `json:"completed"`
}
type todoOutput struct {
	Tasks []task `json:"tasks"`
}
type addInput struct {
	Title string `json:"title"`
}
type completeInput struct {
	ID string `json:"id"`
}

func main() {
	html, err := os.ReadFile("public/todo-widget.html")
	if err != nil {
		log.Fatal(err)
	}
	server := mcp.NewServer(&mcp.Implementation{Name: "todo-plugin-server", Version: "0.1.0"}, nil)
	// This local demonstration keeps tasks in memory until the server exits.
	var mu sync.Mutex
	tasks := []task{}
	nextID := 1
	reply := func(message string) (*mcp.CallToolResult, todoOutput, error) {
		snapshot := append([]task{}, tasks...)
		return &mcp.CallToolResult{Content: []mcp.Content{&mcp.TextContent{Text: message}}}, todoOutput{Tasks: snapshot}, nil
	}
	schema := func(field string) map[string]any {
		return map[string]any{"type": "object", "properties": map[string]any{field: map[string]any{"type": "string", "minLength": 1}}, "required": []string{field}, "additionalProperties": false}
	}
	meta := mcp.Meta{"ui": map[string]any{"resourceUri": "ui://widget/todo.html"}}
	mcp.AddTool(server, &mcp.Tool{Name: "add_todo", Title: "Add todo", Description: "Creates a todo item with the given title.", InputSchema: schema("title"), Meta: meta}, func(_ context.Context, _ *mcp.CallToolRequest, input addInput) (*mcp.CallToolResult, todoOutput, error) {
		mu.Lock()
		defer mu.Unlock()
		title := strings.TrimSpace(input.Title)
		if title == "" {
			return reply("Missing title.")
		}
		tasks = append(tasks, task{ID: fmt.Sprintf("todo-%d", nextID), Title: title})
		nextID++
		return reply(fmt.Sprintf("Added %q.", title))
	})
	mcp.AddTool(server, &mcp.Tool{Name: "complete_todo", Title: "Complete todo", Description: "Marks a todo as done by id.", InputSchema: schema("id"), Meta: meta}, func(_ context.Context, _ *mcp.CallToolRequest, input completeInput) (*mcp.CallToolResult, todoOutput, error) {
		mu.Lock()
		defer mu.Unlock()
		for i := range tasks {
			if tasks[i].ID == input.ID {
				tasks[i].Completed = true
				return reply(fmt.Sprintf("Completed %q.", tasks[i].Title))
			}
		}
		return reply(fmt.Sprintf("Todo %s was not found.", input.ID))
	})
	server.AddResource(&mcp.Resource{URI: "ui://widget/todo.html", Name: "todo-widget", MIMEType: "text/html;profile=mcp-app"}, func(context.Context, *mcp.ReadResourceRequest) (*mcp.ReadResourceResult, error) {
		return &mcp.ReadResourceResult{Contents: []*mcp.ResourceContents{{URI: "ui://widget/todo.html", MIMEType: "text/html;profile=mcp-app", Text: string(html)}}}, nil
	})
	transport := mcp.NewStreamableHTTPHandler(func(*http.Request) *mcp.Server { return server }, &mcp.StreamableHTTPOptions{Stateless: true, JSONResponse: true})
	handler := http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path == "/" && r.Method == http.MethodGet {
			w.Header().Set("Content-Type", "text/plain")
			fmt.Fprint(w, "Todo MCP server")
			return
		}
		if r.URL.Path != "/mcp" {
			http.NotFound(w, r)
			return
		}
		w.Header().Set("Access-Control-Allow-Origin", "*")
		w.Header().Set("Access-Control-Expose-Headers", "Mcp-Session-Id")
		if r.Method == http.MethodOptions {
			w.Header().Set("Access-Control-Allow-Methods", "POST, GET, OPTIONS")
			w.Header().Set("Access-Control-Allow-Headers", "content-type, mcp-session-id, mcp-protocol-version")
			w.WriteHeader(http.StatusNoContent)
			return
		}
		transport.ServeHTTP(w, r)
	})
	ctx, cancel := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer cancel()
	port := "8787"
	listener, err := net.Listen("tcp", "127.0.0.1:"+port)
	if err != nil {
		log.Fatal(err)
	}
	httpServer := &http.Server{Handler: handler, ReadHeaderTimeout: 5 * time.Second}
	fmt.Println("Listening on http://" + listener.Addr().String())
	shutdownDone := make(chan struct{})
	go func() {
		defer close(shutdownDone)
		<-ctx.Done()
		shutdownCtx, stop := context.WithTimeout(context.Background(), 5*time.Second)
		defer stop()
		if err := httpServer.Shutdown(shutdownCtx); err != nil {
			log.Print(err)
		}
	}()
	if err := httpServer.Serve(listener); err != nil && !errors.Is(err, http.ErrServerClosed) {
		log.Fatal(err)
	}
	<-shutdownDone
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.*;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.HttpServletStreamableServerTransportProvider;
import io.modelcontextprotocol.spec.McpSchema;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicInteger;
import org.eclipse.jetty.ee10.servlet.*;
import org.eclipse.jetty.server.*;

    var mapper = new JacksonMcpJsonMapper(JsonMapper.builder().build());
    String todoHtml = Files.readString(Path.of("public/todo-widget.html"));
    String todoOutputSchema =
"""
{"type":"object","properties":{"tasks":{"type":"array","items":{"type":"object","properties":{"id":{"type":"string"},"title":{"type":"string"},"completed":{"type":"boolean"}},"required":["id","title","completed"]}}},"required":["tasks"]}
""";
    var todos = new ArrayList<Map<String, Object>>();
    var nextId = new AtomicInteger(1);
    // Permit the local MCP Inspector UI; add other trusted browser origins explicitly.
    var allowedOrigins = List.of("http://localhost:6274", "http://127.0.0.1:6274");
    // Add your public tunnel hostname to this list before connecting ChatGPT.
    var allowedHosts = List.of("localhost:*", "127.0.0.1:*");
    var transport =
        HttpServletStreamableServerTransportProvider.builder()
            .jsonMapper(mapper)
            .mcpEndpoint("/mcp")
            .securityValidator(
                DefaultServerTransportSecurityValidator.builder()
                    .allowedHosts(allowedHosts)
                    .allowedOrigins(allowedOrigins)
                    .build())
            // Sessions close through MCP DELETE or server shutdown; this local demo has no idle
            // expiry.
            .sessionSweepInterval(null)
            .build();
    var resource =
        McpSchema.Resource.builder()
            .name("todo-widget")
            .uri("ui://widget/todo.html")
            .mimeType("text/html;profile=mcp-app")
            .build();
    var server =
        McpServer.sync(transport)
            .serverInfo("todo-plugin-server", "0.1.0")
            .capabilities(
                McpSchema.ServerCapabilities.builder().tools(false).resources(false, false).build())
            .resources(
                new McpServerFeatures.SyncResourceSpecification(
                    resource,
                    (exchange, request) ->
                        new McpSchema.ReadResourceResult(
                            List.of(
                                new McpSchema.TextResourceContents(
                                    resource.uri(), resource.mimeType(), todoHtml)))))
            .toolCall(
                McpSchema.Tool.builder()
                    .name("add_todo")
                    .title("Add todo")
                    .description("Creates a todo item with the given title.")
                    .inputSchema(
                        mapper,
"""
{"type":"object","properties":{"title":{"type":"string","minLength":1}},"required":["title"]}
""")
                    .outputSchema(mapper, todoOutputSchema)
                    .meta(Map.of("ui", Map.of("resourceUri", resource.uri())))
                    .build(),
                (exchange, request) -> {
                  synchronized (todos) {
                    if (!(request.arguments().get("title") instanceof String title)
                        || title.isEmpty())
                      return McpSchema.CallToolResult.builder()
                          .isError(true)
                          .addTextContent("A title string is required.")
                          .build();
                    if (!title.trim().isEmpty())
                      todos.add(
                          Map.of(
                              "id",
                              "todo-" + nextId.getAndIncrement(),
                              "title",
                              title.trim(),
                              "completed",
                              false));
                    return McpSchema.CallToolResult.builder()
                        .structuredContent(Map.of("tasks", List.copyOf(todos)))
                        .isError(false)
                        .build();
                  }
                })
            .toolCall(
                McpSchema.Tool.builder()
                    .name("complete_todo")
                    .title("Complete todo")
                    .description("Marks a todo as done by id.")
                    .inputSchema(
                        mapper,
"""
{"type":"object","properties":{"id":{"type":"string","minLength":1}},"required":["id"]}
""")
                    .outputSchema(mapper, todoOutputSchema)
                    .meta(Map.of("ui", Map.of("resourceUri", resource.uri())))
                    .build(),
                (exchange, request) -> {
                  synchronized (todos) {
                    if (!(request.arguments().get("id") instanceof String id) || id.isEmpty())
                      return McpSchema.CallToolResult.builder()
                          .isError(true)
                          .addTextContent("A todo ID string is required.")
                          .build();
                    for (int i = 0; i < todos.size(); i++) {
                      var todo = todos.get(i);
                      if (id.equals(todo.get("id")))
                        todos.set(
                            i, Map.of("id", id, "title", todo.get("title"), "completed", true));
                    }
                    return McpSchema.CallToolResult.builder()
                        .structuredContent(Map.of("tasks", List.copyOf(todos)))
                        .isError(false)
                        .build();
                  }
                })
            .build();
    var httpServer = new Server();
    var connector = new ServerConnector(httpServer);
    connector.setHost("127.0.0.1");
    connector.setPort(8787);
    httpServer.addConnector(connector);
    var context = new ServletContextHandler();
    context.setContextPath("/");
    context.addServlet(new ServletHolder(transport), "/mcp");
    context.addServlet(
        new ServletHolder(
            new jakarta.servlet.http.HttpServlet() {
              @Override
              protected void doGet(
                  jakarta.servlet.http.HttpServletRequest request,
                  jakarta.servlet.http.HttpServletResponse response)
                  throws java.io.IOException {
                if (!request.getRequestURI().equals("/")) {
                  response.sendError(404);
                  return;
                }
                response.setContentType("text/plain");
                response.getWriter().write("Todo MCP server");
              }
            }),
        "/");
    var cors =
        new FilterHolder(
            (jakarta.servlet.Filter)
                (request, response, chain) -> {
                  var req = (jakarta.servlet.http.HttpServletRequest) request;
                  var res = (jakarta.servlet.http.HttpServletResponse) response;
                  var origins = Collections.list(req.getHeaders("Origin"));
                  if (!origins.isEmpty()
                      && (origins.size() != 1 || !allowedOrigins.contains(origins.get(0)))) {
                    res.sendError(403, "Untrusted Origin");
                    return;
                  }
                  res.setHeader("Vary", "Origin");
                  if (!origins.isEmpty())
                    res.setHeader("Access-Control-Allow-Origin", origins.get(0));
                  res.setHeader("Access-Control-Expose-Headers", "Mcp-Session-Id");
                  if (req.getMethod().equals("OPTIONS")) {
                    res.setHeader("Access-Control-Allow-Methods", "POST, GET, DELETE, OPTIONS");
                    res.setHeader(
                        "Access-Control-Allow-Headers",
                        "content-type, mcp-session-id, mcp-protocol-version");
                    res.setStatus(204);
                    return;
                  }
                  chain.doFilter(request, response);
                });
    cors.setAsyncSupported(true);
    context.addFilter(cors, "/mcp", EnumSet.of(jakarta.servlet.DispatcherType.REQUEST));

    httpServer.setHandler(context);
    try {
      httpServer.start();
      httpServer.join();
    } finally {
      server.closeGracefully();
      httpServer.stop();
    }
```

```csharp
using System.Text.Json;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Http;
using Microsoft.Extensions.DependencyInjection;
using ModelContextProtocol;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;


// Requires ModelContextProtocol.AspNetCore and Microsoft.AspNetCore.App.
// Run through the example registry from a directory containing the guide's
// public/todo-widget.html. This local in-memory server listens on port 8787.
// Configure trusted public hosts/origins and authentication before hosting it.

const string resourceUri = "ui://widget/todo.html";
const string mimeType = "text/html;profile=mcp-app";
// Build/copy the browser asset from the preceding guide step first.
string todoHtml = await File.ReadAllTextAsync("public/todo-widget.html");
var todos = new List<Dictionary<string, object>>();
int nextId = 1;
var gate = new object();
string[] origins = ["http://localhost:6274", "http://127.0.0.1:6274"];
var outputSchema = new
{
    type = "object",
    properties = new
    {
        tasks = new
        {
            type = "array",
            items = new
            {
                type = "object",
                properties = new
                {
                    id = new { type = "string" },
                    title = new { type = "string" },
                    completed = new { type = "boolean" },
                },
                required = new[] { "id", "title", "completed" },
            },
        },
    },
    required = new[] { "tasks" },
};

// Deserialize the SDK protocol types with their wire names so _meta,
// resourceUri and structuredContent keep their exact MCP spelling.
Tool MakeTool(string name, string title, string description, string field) =>
    ProtocolValue<Tool>(new
    {
        name,
        title,
        description,
        inputSchema = new
        {
            type = "object",
            properties = new Dictionary<string, object>
            {
                [field] = new { type = "string", minLength = 1 },
            },
            required = new[] { field },
        },
        outputSchema,
        _meta = new { ui = new { resourceUri } },
    });

var builder = WebApplication.CreateBuilder();
builder.WebHost.UseUrls("http://127.0.0.1:8787");
builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new Implementation
    {
        Name = "todo-plugin-server",
        Version = "0.1.0",
    };
})
    .WithHttpTransport()
    .WithListResourcesHandler((_, _) => ValueTask.FromResult(
        ProtocolValue<ListResourcesResult>(new
        {
            resources = new[]
            {
                new { uri = resourceUri, name = "todo-widget", mimeType },
            },
        })))
    .WithReadResourceHandler((request, _) =>
    {
        if (request.Params?.Uri != resourceUri)
        {
            throw new McpException("Unknown resource URI");
        }
        return ValueTask.FromResult(ProtocolValue<ReadResourceResult>(new
        {
            contents = new[] { new { uri = resourceUri, mimeType, text = todoHtml } },
        }));
    })
    .WithListToolsHandler((_, _) => ValueTask.FromResult(new ListToolsResult
    {
        Tools =
        [
            MakeTool("add_todo", "Add todo", "Creates a todo item with the given title.", "title"),
            MakeTool("complete_todo", "Complete todo", "Marks a todo as done by id.", "id"),
        ],
    }))
    .WithCallToolHandler((request, _) =>
    {
        var parameters = request.Params;
        string? name = parameters?.Name;
        if (name is not ("add_todo" or "complete_todo"))
        {
            throw new McpException("Unknown tool");
        }
        string field = name == "add_todo" ? "title" : "id";
        if (parameters?.Arguments is null ||
            !parameters.Arguments.TryGetValue(field, out JsonElement value) ||
            value.ValueKind != JsonValueKind.String || value.GetString()!.Length == 0)
        {
            return ValueTask.FromResult(ProtocolValue<CallToolResult>(new
            {
                isError = true,
                content = new[] { new { type = "text", text = $"A {field} string is required." } },
            }));
        }
        lock (gate)
        {
            string text = value.GetString()!;
            string message;
            if (name == "add_todo")
            {
                string title = text.Trim();
                if (title.Length > 0)
                {
                    todos.Add(new Dictionary<string, object>
                    {
                        ["id"] = $"todo-{nextId++}",
                        ["title"] = title,
                        ["completed"] = false,
                    });
                }
                message = title.Length > 0 ? $"Added {title}" : "A title is required.";
            }
            else
            {
                var todo = todos.Find(item => (string)item["id"] == text);
                if (todo is not null)
                {
                    todo["completed"] = true;
                }
                message = todo is null ? $"Todo {text} not found." : $"Completed {text}";
            }
            // Serialize the snapshot while holding the lock.
            return ValueTask.FromResult(ProtocolValue<CallToolResult>(new
            {
                isError = false,
                content = new[] { new { type = "text", text = message } },
                structuredContent = new { tasks = todos },
            }));
        }
    });

var app = builder.Build();
app.Use(async (context, next) =>
{
    // Restrict local hostnames and browser origins, including preflight.
    var origin = context.Request.Headers["Origin"];
    if (context.Request.Host.Host is not ("localhost" or "127.0.0.1") ||
        (origin.Count > 0 &&
         (origin.Count != 1 || !origins.Contains(origin.ToString(), StringComparer.Ordinal))))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    context.Response.Headers["Vary"] = "Origin";
    if (context.Request.Headers.ContainsKey("Origin"))
    {
        context.Response.Headers["Access-Control-Allow-Origin"] = origin.ToString();
    }
    context.Response.Headers["Access-Control-Expose-Headers"] = "Mcp-Session-Id";
    if (HttpMethods.IsOptions(context.Request.Method))
    {
        context.Response.Headers["Access-Control-Allow-Methods"] = "GET, POST, DELETE, OPTIONS";
        context.Response.Headers["Access-Control-Allow-Headers"] =
            "content-type, mcp-session-id, mcp-protocol-version";
        context.Response.StatusCode = StatusCodes.Status204NoContent;
        return;
    }
    await next(context);
});
app.MapGet("/", () => Results.Text("Todo MCP server"));
app.MapMcp("/mcp");

await using (app)
{
    await app.RunAsync();
}

static T ProtocolValue<T>(object value) =>
    JsonSerializer.Deserialize<T>(JsonSerializer.Serialize(value))
    ?? throw new JsonException("An MCP protocol value was null.");
```

```ruby
require "mcp"
require "rackup"
require "rackup/handler/webrick"

todo_html = File.read("public/todo-widget.html")
TODO_OUTPUT_SCHEMA = {
  type: "object",

  properties: {
    tasks: {
      type: "array",

      items: {
        type: "object",

        properties: {
          id: { type: "string" },
          title: { type: "string" },
          completed: { type: "boolean" }
        },
        required: ["id", "title", "completed"],

        additionalProperties: false
      }
    }
  },
  required: ["tasks"],

  additionalProperties: false
}.freeze

class TodoList
  def initialize
    @tasks = []
    @next_id = 1
    @mutex = Mutex.new
  end

  def add(title)
    @mutex.synchronize do
      title = title.strip
      next reply("Missing title.") if title.empty?

      @tasks << {
        id: "todo-#{@next_id}",
        title: title,
        completed: false
      }
      @next_id += 1
      reply("Added #{title.inspect}.")
    end
  end

  def complete(id)
    @mutex.synchronize do
      task = @tasks.find { |item| item[:id] == id }
      next reply("Todo #{id} was not found.") unless task

      task[:completed] = true
      reply("Completed #{task[:title].inspect}.")
    end
  end

  private

  def reply(message)
    MCP::Tool::Response.new(
      [
        {
          type: "text",
          text: message
        }
      ],
      structured_content: { tasks: @tasks.map(&:dup) }
    )
  end
end

class AddTodo < MCP::Tool
  tool_name "add_todo"
  title "Add todo"
  description "Creates a todo item with the given title."
  input_schema(
    properties: {
      title: {
        type: "string",
        minLength: 1
      }
    }, required: ["title"], additionalProperties: false
  )
  output_schema(TODO_OUTPUT_SCHEMA)
  meta(ui: { resourceUri: "ui://widget/todo.html" })

  def self.call(title:, server_context:)
    server_context.fetch(:todos).add(title)
  end
end

class CompleteTodo < MCP::Tool
  tool_name "complete_todo"
  title "Complete todo"
  description "Marks a todo as done by id."
  input_schema(
    properties: {
      id: {
        type: "string",
        minLength: 1
      }
    }, required: ["id"], additionalProperties: false
  )
  output_schema(TODO_OUTPUT_SCHEMA)
  meta(ui: { resourceUri: "ui://widget/todo.html" })

  def self.call(id:, server_context:)
    server_context.fetch(:todos).complete(id)
  end
end

widget = MCP::Resource.define(uri: "ui://widget/todo.html", name: "todo-widget", mime_type: "text/html;profile=mcp-app") do
  [MCP::Resource::TextContents.new(uri: "ui://widget/todo.html", mime_type: "text/html;profile=mcp-app", text: todo_html)]
end
server = MCP::Server.new(
  name: "todo-plugin-server", version: "0.1.0", tools: [AddTodo, CompleteTodo],
  resources: [widget], server_context: { todos: TodoList.new }
)
transport = MCP::Server::Transports::StreamableHTTPTransport.new(server, stateless: true, enable_json_response: true)
mcp_app = Rack::URLMap.new("/mcp" => transport)
app = lambda do |environment|
  path, method = environment.values_at("PATH_INFO", "REQUEST_METHOD")
  headers = {
    "access-control-allow-origin" => "*",
    "access-control-expose-headers" => "Mcp-Session-Id"
  }
  if path == "/mcp" && method == "OPTIONS"
    [
      204, headers.merge(
        "access-control-allow-methods" => "POST, GET, OPTIONS",
        "access-control-allow-headers" => "content-type, mcp-session-id"
      ), []
    ]
  elsif path == "/" && method == "GET"
    [200, { "content-type" => "text/plain" }, ["Todo MCP server"]]
  elsif path == "/mcp" && ["POST", "GET", "DELETE"].include?(method)
    status, response_headers, body = mcp_app.call(environment)
    [status, response_headers.merge(headers), body]
  else
    [404, { "content-type" => "text/plain" }, ["Not Found"]]
  end
end

Rackup::Handler::WEBrick.run(app, Host: "127.0.0.1", Port: Integer(ENV.fetch("PORT", "8787"))) do |http_server|
  trap("INT") { http_server.shutdown }
  trap("TERM") { http_server.shutdown }
end
```

This snippet also responds to `GET /` for health checks, handles CORS preflight for `/mcp`, and returns `404 Not Found` for OAuth discovery routes you are not using yet. That keeps ChatGPT from surfacing 502 errors while you iterate without authentication.

<a name="section-1917"></a>

#### Run locally

If you're using a web framework like React, build your component into static assets so the HTML template can inline them.
Usually, you can run a build command such as `npm run build` to produce a `dist` directory with your compiled assets.

In this quickstart, since we're using vanilla HTML, no build step is required.

For Java, run the server class’s `main` method from your IDE or build tool with the Maven dependencies on the runtime classpath. Set the working directory to the project directory containing `public/todo-widget.html`. The Java server listens at `http://localhost:8787/mcp`; leave it running while testing with MCP Inspector.

Start the MCP server on `http://localhost:/mcp` from the directory that contains your server file.

For TypeScript, make sure you have `"type": "module"` in your `package.json` file:

```json
{
  "type": "module",
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.20.2",
    "@modelcontextprotocol/ext-apps": "^1.0.1",
    "zod": "^3.25.76"
  }
}
```

Run the TypeScript server with the following command:

```bash
node --experimental-strip-types server.ts
```

Run the Ruby version with `ruby server.rb`. The Ruby server accepts a `PORT` environment variable and reports startup through WEBrick.

By default, the servers serve `http://localhost:8787/mcp`.

The TypeScript server prints `Todo MCP server listening on http://localhost:8787/mcp` when ready.

<a name="section-1918"></a>

#### Test with MCP Inspector

You can use the [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) to test your server locally.

```bash
npx @modelcontextprotocol/inspector@latest
```

This opens the MCP Inspector interface. Select **Streamable HTTP**, enter
`http://localhost:8787/mcp`, and connect to test your server and inspect its
tool responses.

<a name="section-1919"></a>

#### Expose your server to the public internet

For ChatGPT to access your server during development, you need to expose it to the public internet. You can use a tool such as [ngrok](https://ngrok.com/) to open a tunnel to your local server.

```bash
ngrok http <port>
```

This will give you a public URL like `https://.ngrok.app` that you can use to access your server from ChatGPT.

For Java, add your tunnel's exact hostname (for example, `your-tunnel.ngrok.app`, without `https://` or a path) to `allowedHosts`, then restart the server. Update the entry if your tunnel URL changes. Requests with other hostnames are rejected. Keep `allowedOrigins` restricted to trusted browser origins; ChatGPT's server connection does not require adding the tunnel URL to that list.

When you connect your MCP server in ChatGPT, provide the public URL with
the `/mcp` path (for example, `https://.ngrok.app/mcp`).

<a name="section-1920"></a>

#### Connect your MCP server in ChatGPT

Once your MCP server and web component work locally, connect the server in
ChatGPT:

1. Go to [ChatGPT Plugins](https://chatgpt.com/plugins), select the plus button, then **Add custom MCP server**.
2. Paste the HTTPS + `/mcp` URL from your tunnel or deployment (for example, `https://.ngrok.app/mcp`), name the connection, and configure authentication.
3. Review the risk warning, select **I understand and want to continue**, then **Create as a plugin**.
4. Install the resulting plugin, open a new chat, type `@` in the prompt box, and select the plugin. Prompt the model (for example, “Add a new task to read my book”). ChatGPT will stream tool payloads so you can confirm inputs and outputs.

<a name="section-1921"></a>

#### Next steps

From there, you can iterate on the UI/UX, prompts, tool metadata, and the overall experience.

Refresh the plugin connection after each change to the MCP server (tools,
metadata, and related configuration). You can do this from the detail page at
[ChatGPT plugins](https://chatgpt.com/plugins).

When you're preparing for public distribution, review
[Submit plugins](https://developers.openai.com/plugins/deploy/submission), the
[Plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines), and
[Brainstorm plugin use cases](https://developers.openai.com/plugins/plan/use-case). If you're building a UI, you
can also review the [UI guidelines](https://developers.openai.com/plugins/concepts/ui-guidelines).

Once you understand the basics, you can
[build richer UI](https://developers.openai.com/plugins/build/chatgpt-ui), [authenticate
users](https://developers.openai.com/plugins/build/auth) when needed, and
[manage state](https://developers.openai.com/plugins/build/chatgpt-ui#manage-state).

<a name="section-1922"></a>

### Memories

Source: [Memories](customization/memories.md)

Memories let ChatGPT and Codex carry useful context from earlier work into
future work.
ChatGPT web uses ChatGPT memory, while local Codex clients use a separate local
memory store and controls.

Keep required team guidance in `AGENTS.md` or checked-in documentation. Treat
memories as a helpful recall layer, not as the only source for rules that must
always apply.

In the ChatGPT desktop app, use `/memories` to choose whether a chat can use
local memories or contribute to future memories. In **Settings >
Personalization**, use **Enable Codex memories** to turn the feature on or off
for the selected machine. Use **Allow memories from tool-assisted chats** to
choose whether chats that use MCP tools or web search can contribute to future
memories.

To reset the selected machine's memory store, select **Delete Codex memories**
and confirm. On the local machine, this also clears Computer History when that
feature is available.

Manage ChatGPT memory from **Settings > Personalization**. On the web, ChatGPT uses
the memory settings available to your account and workspace; it doesn't use a
local Codex memory store or local memory controls.

In Codex CLI, use `/memories` in an interactive session to control whether the
current chat can use existing local memories or become an input for future
memories. See [Configure local memories](codex-manual--part-5.md#section-1927) if the
command isn't available.

The IDE extension uses the connected Codex host's local memory store. When
memories are enabled for that host, use the same chat-level controls as Codex
CLI.

[Computer History](customization/computer-history.md) is a macOS desktop
feature that turns activity across allowed apps and websites into memories and
a timeline that ChatGPT and Codex can reference.

<a name="section-1923"></a>

#### How local Codex memories work

After you enable memories, Codex can turn useful context from eligible prior
chats into local memory files. Codex skips active or short-lived sessions,
redacts secrets from generated memory fields, and updates memories in the
background instead of immediately at the end of every chat.

Memories may not update right away when a chat ends. Codex waits until a
chat has been idle long enough to avoid summarizing work that's still in
progress.

Memory generation can also skip a background pass when your Codex rate-limit
remaining percentage is below the configured threshold, so Codex doesn't spend
quota when you're near a limit.

<a name="section-1924"></a>

#### Local memory storage

Codex stores memories under your Codex home directory. By default, that's
`~/.codex`. See [Config and state locations](config-file/config-advanced.md)
for how Codex uses `CODEX_HOME`.

When you enable memories in a fresh Codex home, the CLI uses
`$CODEX_HOME/memories_v2/` by default. If `$CODEX_HOME/memories/` already
exists, the CLI continues to use that store by default. Set
`memories.version` to choose a version explicitly. With no explicit version,
`memories.dual_write = false` keeps even a fresh profile on v1.

In the desktop app, check both `$CODEX_HOME/memories/` and
`$CODEX_HOME/memories_v2/` for generated summaries and supporting evidence
from prior chats. During the migration, a new local chat with memories enabled
can read from `memories/` and write to both directories, even on a fresh profile.

Treat these files as generated state. You can inspect them when troubleshooting
or before sharing your Codex home directory, but don't rely on editing them by
hand as your primary control surface.

<a name="section-1925"></a>

#### Control local memories per chat

In the ChatGPT desktop app and Codex TUI, use `/memories` to control memory behavior for
the current chat. Chat-level choices let you decide whether the current
chat can use existing memories and whether Codex can use the chat to
generate future memories.

Chat-level choices don't change your global memory settings.

<a name="section-1926"></a>

#### Review local memories

Don't store secrets in memories. Codex redacts secrets from generated memory
fields, but you should still review memory files before sharing your Codex home
directory or generated memory artifacts.

<a name="section-1927"></a>

#### Configure local memories

Local Codex memories are off by default. In the ChatGPT desktop app, open
**Settings > Personalization** and turn on **Enable Codex memories**.

For config-based setup, add the feature flag to `config.toml`:

```toml
[features]
memories = true
```

For config file locations and the full list of memory-related settings, see
[Config basics](config-file/config-basic.md) and the [configuration
reference](https://learn.chatgpt.com/docs/config-file/config-reference).

Common memory-specific settings include:

- `memories.generate_memories`: controls whether newly created chats can be
  stored as memory-generation inputs.
- `memories.use_memories`: controls whether Codex injects existing memories into
  future sessions.
- `memories.disable_on_external_context`: when `true`, keeps chats that used
  external context such as MCP tool calls, web search, or tool search out of
  memory generation. The older `memories.no_memories_if_mcp_or_web_search` key
  is still accepted as an alias.
- `memories.min_rate_limit_remaining_percent`: controls the minimum remaining
  Codex rate-limit percentage required before memory generation starts.
- `memories.extract_model`: overrides the model used for per-chat memory
  extraction.
- `memories.consolidation_model`: overrides the model used for global memory
  consolidation.

<a name="section-1928"></a>

### Model Context Protocol

Source: [Model Context Protocol](extend/mcp.md)

Model Context Protocol (MCP) lets ChatGPT and Codex use tools and information from other systems. An MCP server describes the available tools and handles their requests—for example, looking up a ticket or retrieving documentation.

Choose the path that fits your task:

- **Build a connection:** Use [Plugin Creator and Sites](codex-manual.md) to create a plugin for your team's system.
- **Use an existing server:** [Connect it to ChatGPT or Codex](codex-manual--part-5.md#section-1945), with setup options for web, desktop, CLI, and IDE.

_Example: checking a ticket in your team's support system._

A plugin packages an MCP connection for use in ChatGPT. Plugins can also contain skills with reusable instructions. If you only need instructions, see [Build plugins](build-plugins.md).

<a name="section-1929"></a>

#### Build an MCP plugin with Plugin Creator and Sites

Use Plugin Creator to create and edit your plugin, and [Sites](https://help.openai.com/en/articles/20001547-hosting-a-plugin-with-chatgpt-sites) to host its MCP server.

<a name="section-1930"></a>

#### Before you start

Check the [Plugins directory](https://chatgpt.com/plugins) first. If you need a new connection, gather your system's API documentation and an approved way to connect. Ask the system owner if you need help.

The example below creates a **Support Ticket Lookup** plugin. Replace **[ticketing system]** with your system's name.

<a name="section-1931"></a>

#### Using ChatGPT Enterprise?

Ask your workspace owner or admin to check **Workspace settings → Permissions & roles**:

- **Use plugins** to create, edit, and use plugins. Editing also requires edit access to the plugin.
- **Sites** access to create and publish your Site.
- **Upload plugins** and **Create plugins with MCPs** for the Site owner who publishes the MCP-backed plugin.

**Use plugins** is on by default; the two MCP publishing permissions are off by default. See [Sites access](https://help.openai.com/en/articles/20001338-managing-chatgpt-sites-for-your-workspace) and [plugin permissions](https://help.openai.com/en/articles/20001547-hosting-a-plugin-with-chatgpt-sites).

<a name="section-1932"></a>

#### 1. Create your plugin

Start a ChatGPT chat, select **@Plugin Creator**, and attach your API documentation. Describe the task:

**Create your plugin:**

```text
Create a Support Ticket Lookup plugin with an MCP server hosted on Sites, using the attached [ticketing system] API docs. Let me look up a ticket's status, owner, and latest update by ticket number. Make it read-only and tell me what's needed to connect it.
```

Still arranging API access? Ask Plugin Creator to use sample data for now.

<a name="section-1933"></a>

#### 2. Connect your system

In the same conversation, ask Plugin Creator to connect the server to your system's API and walk you through sign-in. Use your organization's approved authentication method, and keep passwords, API keys, and other secrets out of chat.

Need help? Send the Plugin Creator conversation and API documentation to your system owner or developer so they can help set up access.

<a name="section-1934"></a>

#### Connection and hosting details

Sites handles sign-in between ChatGPT and your MCP server. Your server still needs an approved connection to your system's API, which controls the records and actions it can access.

For another host, follow [Build an MCP server](https://developers.openai.com/plugins/build/mcp-server), then [Connect and test your plugin](https://developers.openai.com/plugins/deploy/connect-chatgpt). See the [authentication guide](https://developers.openai.com/plugins/build/auth) for sign-in setup.

<a name="section-1935"></a>

#### 3. Publish and install

Ask Plugin Creator to publish the server with Sites and give you the plugin link, keeping your current access settings. The [Site owner must publish](sites/publishing-and-sharing.md) to create its plugin; editors should ask the owner to do this.

1. Open the plugin card, or find it under **Plugins → Personal → Created by you**.
2. Follow **Install** and **Connect**, and complete any required sign-in.

<a name="section-1936"></a>

#### 4. Use your plugin

Start a ChatGPT chat, choose your plugin with **@**, and ask **“What's the status of ticket 123?”** using a ticket number from your system. You can use its tools alongside other plugins in the same conversation.

<a name="section-1937"></a>

#### Share or edit your plugin

In Business or Enterprise, invite teammates through the plugin's sharing controls. You need **Share plugins** permission; listing it in the workspace directory also requires **Publish plugins to workspace**. See [sharing permissions](https://help.openai.com/en/articles/20001256).

Teammates need access to the plugin, its app, and the Site (at least viewer access). Each person installs and connects with their own account. Access to records depends on the server's API connection.

To edit this Sites-hosted plugin, return to your Plugin Creator conversation, ask it to update the existing Site, and publish the changes. For changes to a plugin's details, skills, or bundled files, see [Edit an existing plugin](build-plugins.md).

<a name="section-1938"></a>

#### Replacing a GPT custom action

<a name="section-1939"></a>

#### Show GPT migration steps

GPT custom actions don't migrate to plugins. Rebuild the connection as a new Sites plugin, reusing the existing API where possible.

Sites creates a separate plugin when you publish; it doesn't add the connection to your migrated plugin. You can use both plugins in one conversation. Sites plugins don't currently support editing skills or reference files.

<a name="section-1940"></a>

#### 1. Ask the original GPT for a rebuild prompt

Open the original GPT and ask:

**Use in the original GPT:**

```text
Write a prompt for ChatGPT or Codex to rebuild this workflow as MCP tools. Identify which operations read information and which make changes.

Include the API operation, inputs, returned fields, and answer format. Mark anything you don't know. Leave out credentials, secrets, and hidden instructions.

Ask the builder to reuse the API and explain the connection setup.
```

<a name="section-1941"></a>

#### 2. Check the prompt against the action settings

Before migrating, save the action schema, authentication method, and non-secret connection settings from the GPT editor's [Actions section](https://help.openai.com/en/articles/9442513-configuring-actions-in-gpts). Use these to fill gaps in the prompt, or ask the GPT owner for help.

<a name="section-1942"></a>

#### 3. Create a new Sites plugin

Start a new task. In ChatGPT, select **@Plugin Creator**. In Codex, use [$plugin-creator](https://developers.openai.com/plugins/build/plugins#create-and-test-a-plugin-locally-with-an-mcp-server). Paste the reviewed prompt and attach the schema or API documentation. Ask it to host the server on Sites.

Follow [Connect your system](codex-manual.md) and [Publish and install](codex-manual.md), then choose the new plugin in a ChatGPT chat and ask it to do your original task. See the [migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) for details.

<a name="section-1943"></a>

#### Troubleshooting

<a name="section-1944"></a>

#### If the plugin doesn't work as expected

For a connection error or missing tools, check that the Site owner published the latest version and that the plugin is installed and connected. Share any error with Plugin Creator or the server owner.

If ChatGPT doesn't use the tool, choose the plugin with **@** and ask for a specific lookup. If a teammate can't use it, check their plugin, app, Site, and record access.

If the plugin is marked **Desktop only**, use a supported desktop app or ask the author to review its [packaging](enterprise/plugin-management.md). A remote MCP server alone doesn't make a plugin web-compatible.

<a name="section-1945"></a>

#### Connect an existing MCP server

ChatGPT web uses remote MCP tools through plugins. If you already have a server, follow [Connect and test your plugin](https://developers.openai.com/plugins/deploy/connect-chatgpt). Local Codex clients can also connect directly to MCP servers and share their configuration.

Choose your surface to see its setup and configuration options.

The ChatGPT desktop app, Codex CLI, and IDE extension support MCP servers and
share MCP configuration for the same Codex host.

The supported server features below apply to MCP servers configured on a Codex
host. Hosted plugin tools can have different capabilities.

<a name="section-1946"></a>

#### Supported MCP features

- **STDIO servers**: Servers that run as a local process (started by a command).
  - Environment variables
- **Streamable HTTP servers**: Servers that you access at an address.
  - Bearer token authentication
  - OAuth authentication, including Client ID Metadata Documents (CIMD) and
    Dynamic Client Registration (DCR)
  - ChatGPT session authentication for trusted first-party servers
- **Server instructions**: Codex reads the MCP `instructions` field returned during initialization and uses it as server-wide guidance alongside the server's tools.

If you build or maintain an MCP server for Codex, use `instructions` for cross-tool workflows, constraints, and rate limits that apply across the server. Keep the first 512 characters self-contained so the most important guidance is available when Codex is deciding how to use the server.

<a name="section-1947"></a>

#### Connect Codex to an MCP server

Codex stores MCP configuration in `config.toml` alongside other Codex configuration settings. By default this is `~/.codex/config.toml`, but you can also scope MCP servers to a project with `.codex/config.toml` (trusted projects only).

The ChatGPT desktop app, Codex CLI, and IDE extension share this configuration.
Once you configure your MCP servers, you can switch among those clients without
redoing setup.

<a name="section-1948"></a>

#### Configure in the ChatGPT desktop app

1. Open **Settings**, then select **MCP servers**.
2. Select **Add server**.
3. Enter a name, choose **STDIO** or **Streamable HTTP**, and provide the
   server's command or URL.
4. Save the server, then select **Restart**.

The server list shows which servers are enabled and which require OAuth. Select
**Authenticate** when an OAuth server requires sign-in. In the composer, type `/mcp`
to view connected servers.

<a name="section-1949"></a>

#### Use MCP-backed tools in ChatGPT web

Continuing a conversation using Local computer access with Work Cloud on another device doesn't install plugins or grant access to connected accounts.

In Local computer access with Work Cloud, the enterprise `mcp_servers` TOML requirement in Agent Security applies to local executors. Cloud containers retain Work Cloud policies. Local MCP servers and transports may not be available in the cloud; check connectivity and authentication separately.

For enterprise hooks in Local computer access with Work Cloud:

- **Enterprise hooks.** Where enabled for your workspace, Local computer access with Work Cloud supports admin-defined MCP hooks that run on the cloud coordinator (orchestrator) for supported lifecycle and tool events. Command hooks and hooks from local configuration or plugins are not supported with cloud orchestration, even when tools execute locally.
- **Auditing.** Before relying on these hooks, test the callback connection, confirm the events it receives, and check how failures affect the task. MCP hooks do not provide a complete Compliance API audit trail.
- **Limitations:** Command hooks and hooks from local configuration or plugins are not supported with cloud orchestration, even when tools execute locally. Consumers do not have hooks support in this feature. When both orchestration and execution are local, existing supported hooks continue to work in local-only Work and Codex threads. Admins can still configure supported managed hooks in Agent Security for those workflows.

See [Hooks](hooks.md) and the [Configuration Reference](config-file/config-reference.md) for support scope.

In ChatGPT, install a [plugin](plugins.md) to use its bundled connectors
and remote MCP tools. Workspace administrators can control which plugins and tools
are available.

ChatGPT web doesn't read local Codex configuration files or expose the local
Codex command menu. Open the **Plugins** tab to browse and manage available
tools.

<a name="section-1950"></a>

#### Configure with the CLI

<a name="section-1951"></a>

#### Add an MCP server

```bash
codex mcp add <server-name> --env VAR1=VALUE1 --env VAR2=VALUE2 -- <stdio server-command>
```

For example, to add Context7 (a free MCP server for developer documentation), you can run the following command:

```bash
codex mcp add context7 -- npx -y @upstash/context7-mcp
```

<a name="section-1952"></a>

#### Other CLI commands

Run `codex mcp list` to see configured servers. To see all available MCP
commands, run `codex mcp --help`. For a server that supports OAuth, run
`codex mcp login `. If you're using a terminal without a local
browser, run `codex mcp login  --no-browser`. Open the printed
authorization URL in a browser and sign in. Paste the full redirect URL back
into the terminal, even if the browser can't load the callback page.

<a name="section-1953"></a>

#### Terminal UI (TUI)

In the `codex` TUI, use `/mcp` to see your active MCP servers.

<a name="section-1954"></a>

#### Configure in the IDE extension

1. Open the gear menu, then select **MCP servers**.
2. Select **Add server**.
3. Enter a name, choose **STDIO** or **Streamable HTTP**, and provide the
   server's command or URL.
4. Save the server, then select **Restart extension**.

The MCP server list shows which servers are enabled and which require OAuth.
Select **Authenticate** when an OAuth server requires sign-in.

<a name="section-1955"></a>

#### Configure with config.toml

For more fine-grained control, edit `~/.codex/config.toml` or a project-scoped
`.codex/config.toml`. See the [configuration reference](config-file/config-reference.md)
for a searchable list of every supported MCP option.

Configure each MCP server with a `[mcp_servers.]` table in the configuration file.

<a name="section-1956"></a>

#### STDIO servers

- `command` (required): The command that starts the server.
- `args` (optional): Arguments to pass to the server.
- `env` (optional): Environment variables to set for the server.
- `env_vars` (optional): Environment variables to allow and forward.
- `cwd` (optional): Working directory to start the server from.

`env_vars` can contain plain variable names or objects with a source:

```toml
env_vars = ["LOCAL_TOKEN", { name = "REMOTE_TOKEN", source = "remote" }]
```

String entries and `source = "local"` read from Codex's local environment.
`source = "remote"` reads from the remote executor environment and requires
remote MCP stdio.

<a name="section-1957"></a>

#### Streamable HTTP servers

- `url` (required): The server address.
- `auth` (optional): Authentication to try after configured bearer tokens and
  authorization headers. Use `oauth` (the default) for stored MCP OAuth
  credentials. Use `chatgpt` to use the current ChatGPT session for the trusted
  first-party ChatGPT origin, with stored OAuth as a fallback.
- `bearer_token_env_var` (optional): Environment variable name for a bearer token to send in `Authorization`.
- `http_headers` (optional): Map of header names to static values.
- `env_http_headers` (optional): Map of header names to environment variable names (values pulled from the environment).
- `http_headers_helper` (optional): Local command that prints a JSON object of
  header names and string values, such as `{"X-Auth": "temporary-token"}`.
  Supported for HTTP MCP connections made from the local environment; not for
  stdio servers or connections made through a remote execution environment.

Codex caches helper headers for the connection. After a same-origin POST
returns `401` or `403`, it refreshes the headers once and retries only if the
helper returns changed values. Explicit bearer tokens and OAuth credentials
take precedence over a helper-provided `Authorization` header.
An OAuth `403` response that reports insufficient scope doesn't trigger a
helper refresh.

If no credential source resolves, Codex can connect to the server without
authentication. Run `codex mcp login ` separately to start an MCP
OAuth login.

<a name="section-1958"></a>

#### Other configuration options

- `environment_id` selects the environment for a stdio or Streamable HTTP
  server. It defaults to `local`. To connect through a remote executor, use
  its registered environment ID.
- `startup_timeout_sec` (optional): Timeout (seconds) for the server to start. Default: `10`.
- `tool_timeout_sec` (optional): Timeout (seconds) for the server to run a tool. Default: `60`.
- `enabled` (optional): Set `false` to disable a server without deleting it.
- Set `required = true` to make startup fail if this enabled server isn't
  ready. By default, `startup_readiness = "connection"` requires a live connection.
  Set `startup_readiness = "catalog"` to let a valid cached tool catalog
  satisfy that requirement. Tool calls still need a live connection.
- `enabled_tools` (optional): Tool allow list.
- `disabled_tools` (optional): Tool deny list (applied after `enabled_tools`).
- `default_tools_approval_mode` (optional): Default approval behavior for
  tools from this server. Supported values are `auto`, `prompt`, `writes`, and
  `approve`. The `writes` mode prompts for tools that aren't marked read-only.
- `tools..approval_mode` (optional): Per-tool approval behavior override.
- `tools..output_token_limit` (optional): Positive token budget for one
  tool's output, before the standard 20% serialization allowance. Overrides the
  model's default output truncation budget for that tool.

By default, Codex can wait until the first tool call to start an optional
stdio server if it already has a usable tool list for that server. A required
stdio server can also start on first use if you set `startup_readiness = "catalog"`.
Without a cached tool list, Codex starts the server when the thread starts.
Set `features.mcp_lazy_stdio_startup = false` to start these servers with the thread.

The top-level `mcp_optional_startup_grace_ms` setting controls how long Codex
waits for optional MCP servers when building the initial tool catalog. It
defaults to `1000` milliseconds. Set it to `0` to wait for each server's
`startup_timeout_sec` instead. Required servers still use their startup
timeouts.

<a name="section-1959"></a>

#### OAuth client registration and callbacks

When your authorization server requires a pre-registered OAuth client, provide
its client ID when adding the MCP server:

```bash
codex mcp add example --url https://mcp.example.com --oauth-client-id my-client
```

For a confidential client, also pass `--oauth-client-secret`. Read the secret
from an environment variable:

```bash
codex mcp add example --url https://mcp.example.com --oauth-client-id my-client --oauth-client-secret "$MCP_CLIENT_SECRET"
```

This option requires a nonempty client ID and secret. Codex saves the secret as
`mcp_servers.example.oauth.client_secret` in `config.toml`. Keep that file
private and out of version control.

Register the exact callback URL that `codex mcp add` prints. When the
authorization server advertises issuer support, the CLI can print this URL.

```text
OAuth callback URL: http://127.0.0.1/callback
```

For the public client in this example, Codex saves the callback and client ID
in `config.toml` for later logins:

```toml
[mcp_servers.example]
url = "https://mcp.example.com"

[mcp_servers.example.oauth]
client_id = "my-client"
callback_url = "http://127.0.0.1/callback"
```

Newly added pre-registered clients use a stable callback only when the
authorization server advertises
`authorization_response_iss_parameter_supported: true` and provides a metadata
`issuer`. If issuer support isn't advertised, Codex appends a server-specific
callback ID, such as `http://127.0.0.1/callback/XuuuHAzzHOni`. Existing clients
without a saved callback continue using their callback-ID-specific redirect.

During login, callback selection depends on the OAuth configuration and
authorization server metadata:

| OAuth configuration                                                | Issuer support           | Callback used                                                                                                                                      |
| ------------------------------------------------------------------ | ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| `callback_url` without `client_id`                                 | Supported                | The configured callback is used for client registration.                                                                                           |
| `callback_url` without `client_id`                                 | Unsupported              | The configured callback is used for client registration with the server-specific callback ID appended.                                             |
| `client_id` and `callback_url`                                     | Supported                | The configured callback is reused; the authorization response must contain the matching `iss`.                                                     |
| `client_id` and a `callback_url` ending in the correct callback ID | Unsupported              | The configured callback is reused unchanged.                                                                                                       |
| `client_id` and a `callback_url` missing the correct callback ID   | Unsupported              | The configured callback is ignored. Codex uses `mcp_oauth_callback_url`, or `http://127.0.0.1/callback` when unset, with the callback ID appended. |
| `client_id` without a configured `callback_url`                    | Supported or unsupported | Codex uses the global or default callback with the server-specific callback ID appended.                                                           |

The fallback doesn't modify the stored callback URL. Codex derives the callback
ID from the MCP server URL, including its path and query string. The same
selection rules apply to automatic and explicit login.

Set `mcp_oauth_callback_url` when you need a custom callback path or remote
Devbox ingress URL. Newly added pre-registered clients use that URL unchanged
when their provider supports issuer identification. Otherwise, they use the
configured URL with the server-specific callback ID appended. Always register
the exact callback displayed by `codex mcp add`.

For `http://127.0.0.1` callbacks without an explicit port, Codex omits the listener port from
the URL it displays and stores, then inserts the active listener port during
authorization. This substitution doesn't apply to `localhost`, IPv6 hosts,
HTTPS URLs, or callbacks that already include a port. Authorization servers
must accept variable loopback ports under
[RFC 8252, Section 7.3](https://www.rfc-editor.org/rfc/rfc8252#section-7.3).

Set `mcp_oauth_callback_port` to choose a fixed global listener port, or set
`mcp_servers..oauth.callback_port` to override it for one server.
An explicit port in the callback URL doesn't configure the listener. For a
direct loopback callback, use `http://127.0.0.1` without an explicit port or configure the same
explicit port for both the callback URL and listener. A proxied callback can
intentionally use an external URL port that differs from the local listener
port. Local callback URLs bind to the local interface; non-local callback URLs
bind to `0.0.0.0`.

Codex validates any returned `iss` before exchanging the authorization code. A
mismatched `iss` always rejects the response. When issuer support is advertised,
a missing `iss` also rejects it. Neither failure exchanges the code or falls
back to another callback. A malformed callback URL or issuer support advertised
without a metadata issuer also remains a hard failure. See
[Authenticate users](https://developers.openai.com/plugins/build/auth).

Set `mcp_servers..scopes` in `config.toml` to choose OAuth scopes
for a server. To override them for one login, run
`codex mcp login  --scopes read,write`.
If neither is set, Codex requests the scopes in the server's initial
`WWW-Authenticate` challenge. If the challenge omits scopes, Codex uses the
scopes advertised in the protected resource metadata when available.

An empty list (`scopes = []`) still lets the OAuth library choose scopes.
The library can also add `offline_access` when the authorization server supports it.

<a name="section-1960"></a>

#### OAuth client registration

Codex supports [OAuth Client ID Metadata Documents (CIMD)](https://datatracker.ietf.org/doc/draft-ietf-oauth-client-id-metadata-document/)
and Dynamic Client Registration (DCR). By default, Codex automatically chooses
CIMD when the authorization server advertises
`client_id_metadata_document_supported: true`, includes `none` in
`token_endpoint_auth_methods_supported`, and the callback uses a supported
loopback URL. Otherwise, Codex uses DCR when available. A configured OAuth client
ID always takes precedence and skips client registration.

For CIMD without issuer-bound responses, Codex CLI uses a ChatGPT-hosted metadata
document specific to the MCP server:

```text
https://chatgpt.com/oauth/codex/<callback_id>/client.json
```

Codex derives `` from the MCP server URL and includes it in the
loopback redirect URI, such as
`http://127.0.0.1:/callback/`. The metadata document registers
the matching loopback URI without a port. Authorization servers must accept the
port selected at login while matching the host and path exactly, as required by
[RFC 8252](https://www.rfc-editor.org/rfc/rfc8252.html#section-7.3). Custom
callback hosts, paths, or query parameters require DCR or a configured OAuth
client ID.

Codex CLI also supports a stable, shared CIMD document:

```text
https://chatgpt.com/oauth/codex/client.json
```

Codex CLI uses the stable document with the shared `/callback` path when the
authorization server advertises
`authorization_response_iss_parameter_supported: true`, provides a valid
`issuer` in its metadata, and includes a matching `iss` in authorization
responses. Servers without issuer-bound responses use the
callback-specific document.

To choose a registration method for one CLI login, use
`--oauth-client-registration`:

```bash
codex mcp login <server-name> --oauth-client-registration cimd
codex mcp login <server-name> --oauth-client-registration dcr
```

The default is `auto`. Registration choices apply only to the current login and
aren't stored in `config.toml`.

<a name="section-1961"></a>

#### config.toml examples

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
env_vars = ["LOCAL_TOKEN"]

[mcp_servers.context7.env]
MY_ENV_VAR = "MY_ENV_VALUE"
```

```toml
# Optional MCP OAuth callback overrides (used by `codex mcp login`)
mcp_oauth_callback_port = 5555
mcp_oauth_callback_url = "https://devbox.example.internal/callback"
```

```toml
[mcp_servers.figma]
url = "https://mcp.figma.com/mcp"
bearer_token_env_var = "FIGMA_OAUTH_TOKEN"
http_headers = { "X-Figma-Region" = "us-east-1" }
```

```toml
[mcp_servers.chrome_devtools]
url = "http://localhost:3000/mcp"
enabled_tools = ["open", "screenshot"]
disabled_tools = ["screenshot"] # applied after enabled_tools
default_tools_approval_mode = "prompt"
startup_timeout_sec = 20
tool_timeout_sec = 45
enabled = true

[mcp_servers.chrome_devtools.tools.open]
approval_mode = "approve"
output_token_limit = 30000
```

<a name="section-1962"></a>

#### Plugin-provided MCP servers

Installed plugins can bundle MCP servers in their plugin manifest. Those
servers are launched from the plugin, so user config doesn't set their
transport command. User config can still control on/off state and tool policy
under `plugins..mcp_servers.`.

```toml
[plugins."sample@test".mcp_servers.sample]
enabled = true
default_tools_approval_mode = "prompt"
enabled_tools = ["read", "search"]

[plugins."sample@test".mcp_servers.sample.tools.search]
approval_mode = "approve"
```

Plugin-provided HTTP MCP servers can also declare OAuth settings in `.mcp.json`.
Plugin manifests use the camelCase field names `clientId`, `callbackUrl`, and
`callbackPort`:

```json
{
  "mcpServers": {
    "sample": {
      "type": "http",
      "url": "https://mcp.example.com/mcp",
      "oauth": {
        "clientId": "my-pre-registered-client",
        "callbackUrl": "http://127.0.0.1/callback/registered"
      }
    }
  }
}
```

Plugin-provided MCP servers follow the same callback-selection rules as other
MCP servers. If a plugin provides a `clientId`, its provider doesn't support
issuer-bound callbacks, and `callbackUrl` lacks the server-specific callback
ID, Codex ignores that URL for the login and uses `mcp_oauth_callback_url`, or
`http://127.0.0.1/callback` when unset, with the callback ID appended. The
configured `callbackUrl` remains unchanged.

A plugin's `oauth.callbackPort` overrides the global
`mcp_oauth_callback_port`; if neither is set, Codex chooses an ephemeral port.
The port embedded in `callbackUrl` doesn't select the listener port. For a
direct loopback callback with a fixed port, configure both values to match:

```json
{
  "callbackUrl": "http://127.0.0.1:4321/callback/registered",
  "callbackPort": 4321
}
```

For remote ingress or another proxy, the callback URL port and local listener
port can intentionally differ when the proxy forwards to the configured
listener.

<a name="section-1963"></a>

#### Examples of useful MCP servers

The list of MCP servers keeps growing. Here are a few common ones:

- [OpenAI Docs MCP](https://developers.openai.com/learn/docs-mcp): Search and read OpenAI developer docs.
- [Context7](https://github.com/upstash/context7): Connect to up-to-date developer documentation.
- Figma [Local](https://developers.figma.com/docs/figma-mcp-server/local-server-installation/) and [Remote](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/): Access your Figma designs.
- [Playwright](https://www.npmjs.com/package/@playwright/mcp): Control and inspect a browser using Playwright.
- [Chrome Developer Tools](https://github.com/ChromeDevTools/chrome-devtools-mcp/): Control and inspect Chrome.
- [Sentry](https://docs.sentry.io/product/sentry-mcp/#codex): Access Sentry logs.
- [GitHub](https://github.com/github/github-mcp-server): Manage GitHub beyond what `git` supports (for example, pull requests and issues).

<a name="section-1964"></a>

### OpenAI Developers plugin

Source: [OpenAI Developers plugin](https://developers.openai.com/learn/developers-codex-plugin.md)

The OpenAI Developers plugin helps you build AI applications and agents in
ChatGPT and Codex with OpenAI Platform access and OpenAI API setup guidance.
ChatGPT and Codex share its listing in the universal plugin directory.
Adaptations for Claude Code and Cursor bundle the portable developer skills and
public OpenAI Docs MCP server without the Codex-specific Platform connector. In
Codex, the plugin works with the OpenAI Docs skill bundled with your install.

It includes:

- **OpenAI API Platform:** connect ChatGPT or Codex to the
  [OpenAI API Platform](https://platform.openai.com/).
- **OpenAI Docs MCP:** use current OpenAI documentation from Claude Code or
  Cursor.
- **API key setup:** create, save, and connect a project API key from Codex, or
  get guided local `OPENAI_API_KEY` setup in Claude Code and Cursor.
- **Agents SDK:** build and deploy OpenAI Agents SDK apps from an idea, a repo,
  or a prior Codex task.
- **API migration:** when your installation includes the migration skill, migrate
  existing LLM apps and agents to OpenAI or improve their Responses API
  integration through changes designed to preserve behavior and improve
  performance and efficiency. Apply agreed changes incrementally without
  requiring a full rewrite.
- **Troubleshooting:** identify common OpenAI API failures and route
  you to the right next step.

<a name="section-1965"></a>

#### Get started with Codex

If you are new to Codex, start here before installing the plugin:

1. [Download the ChatGPT desktop app](app.md) for macOS or Windows.
2. Follow the [Codex quickstart](quickstart.md) to sign in, choose a
   project, and send your first message.

<a name="section-1966"></a>

#### Install the plugin

Install the OpenAI Developers plugin

1. Open Codex

       Start Codex from your terminal:

       ```bash
       codex
       ```

   2. Open the plugin browser

       Run:

       ```text
       /plugins
       ```

   3. Install the plugin

       Search for **OpenAI Developers**, open it, and select `Install plugin`.

   4. Complete any setup prompts

       If Codex asks you to connect the bundled OpenAI Platform app, complete
       that setup so the plugin can create project API keys when needed.

   5. Start a new chat

       Start a new chat before using the plugin for the first time.

1. Open the plugin settings

       In the Claude app, open **Settings**, then select **Plugins**.

   2. Add the marketplace

       Select **Add** in the top-right corner, then choose **Add Marketplace**.
       In the modal, select **Add from a repository**.

   3. Add the repository

       Enter `https://github.com/openai/openai-developers-for-claude` and select
       **Sync**. Do not append a `.git` suffix.

   4. Install the plugin

       When **OpenAI Developers** appears, open it and select **Install**.

1. Add the plugin marketplace

       In Claude Code, run:

       ```text
       /plugin marketplace add openai/openai-developers-for-claude
       ```

   2. Install the plugin

       Run:

       ```text
       /plugin install openai-developers@openai-developers
       ```

   3. Start a new session

       Start a new Claude Code session before using the plugin for the first
       time.

1. Open the plugin settings

       In Cursor, open **Settings**, then select **Plugins**.

   2. Add the repository

       Paste `https://github.com/openai/openai-developers-for-cursor` into the
       plugin search box.

   3. Install the plugin

       When **OpenAI Developers** appears, open it and select **Install**.

<a name="section-1967"></a>

#### Use the plugin

After installation, start building with your agent. ChatGPT or Codex can use
the plugin automatically when the task calls for OpenAI Platform interactions,
such as creating API keys or troubleshooting API issues. Claude Code and Cursor
can use the plugin's skills and bundled Docs MCP server for OpenAI API, model,
Agents SDK, and plugin guidance.

The plugin is useful when you want your coding agent to:

- build an app or agent that uses the OpenAI API
- set up OpenAI API access for the app you are building
- diagnose common OpenAI API errors and explain the next step.

<a name="section-1968"></a>

#### Migrate an existing app

When the migration skill is installed, try:

```text
Migrate this app to use OpenAI Responses API best practices.
```

<a name="section-1969"></a>

#### Sample prompts

Build a new app

<a name="section-1970"></a>

#### Build an app with the Responses API

Create a campaign studio that turns a brief into polished copy and generated visual directions.

**Prompt**

```text
Build a full-stack campaign concept studio for marketing teams using the current OpenAI Responses API.

The app should let a user enter a short campaign brief, target audience, product details, tone, and desired channels. It should generate:

- a concise campaign concept
- 3 headline/body copy variants
- a launch checklist
- image prompts and generated images for the campaign direction

Requirements:

- Use the current OpenAI API patterns for the Responses API, not legacy Completions or Chat Completions code.
- Use text generation and image generation in the flow.
- Create a clean, production-quality UI with loading, error, and empty states.
- Keep server-side OpenAI calls off the client and document the client/server boundary.
- Include OPENAI_API_KEY environment variable setup.
- Add a README with install, run, and deployment notes.
- Add a small validation plan and explain where to adjust the model, prompt, and image settings later.

Documentation:

- If the OpenAI Docs skill is available, use it to verify the latest OpenAI API guidance before implementing.
- If the OpenAI Docs skill is not available, install the OpenAI Docs skill and use it.
- If the OpenAI Docs skill cannot be installed or used, use web search to search the latest OpenAI developer documentation on developers.openai.com/api.
- Reference https://developers.openai.com/api/docs/models for guidance on the latest models to use.

Frontend:

- If the Frontend skill is installed, use it for frontend implementation and polish.
- If the Frontend skill is not installed, install the Frontend skill and use it.
```

<a name="section-1971"></a>

#### Build an agent with the Agents SDK

Create a launch-planning agent with a frontend, useful tools, and observability hooks.

**Prompt**

```text
Build a working launch-planning agent app called "Launch Desk" using the current OpenAI Agents SDK.

The app should help an engineering team turn a rough launch idea into an actionable release plan. Users should enter a product brief, audience, launch date, constraints, and available assets in a frontend UI. The agent should respond with a prioritized plan, risk register, owner checklist, launch copy suggestions, and follow-up questions when key details are missing.

Requirements:

- Build a polished frontend for interacting with the agent. Do not make this a CLI-only tool.
- Build the agent with clear instructions and a project structure that separates frontend UI, server/API routes, agent setup, tools, and tests.
- Include useful tool patterns, such as extracting tasks from the brief, checking launch readiness against a rubric, generating owner checklists, and drafting channel-specific launch copy.
- Include streaming or progressive response updates, and verify them end-to-end by posting to the local API route and reading the stream until at least one tool progress event and one model text delta are received.
- Include tracing or observability hooks if idiomatic.
- Include OPENAI_API_KEY environment variable setup and local setup instructions.
- Make it easy for a developer to understand, run, test, and extend with new tools or handoffs.
- Add a README and a validation checklist for the agent behavior, frontend flow, and tool outputs.
- Use current OpenAI API and Agents SDK patterns. Do not use deprecated Assistants API or legacy Chat Completions scaffolding unless you explicitly explain why a compatibility shim is needed.

Local run and verification requirement:
After implementing, start the frontend and backend dev servers in a way that can actually reach the OpenAI API from the server process. If the environment uses sandboxed command execution, do not assume localhost success means OpenAI API access works. Verify the agent endpoint with a real streamed POST request to the local API and confirm that it emits at least one tool event and one model text delta. If the server cannot reach the OpenAI API, diagnose and fix the server run mode or clearly report the exact blocker.

Do not finish after only checking /api/health, Vite startup, TypeScript, or unit tests. The final verification must include an end-to-end agent call through the frontend/API route using the configured OPENAI_API_KEY.

Documentation:

- If the OpenAI Docs skill is available, use it to verify the latest OpenAI API guidance before implementing.
- If the OpenAI Docs skill is not available, install the OpenAI Docs skill and use it.
- If the OpenAI Docs skill cannot be installed or used, use web search to search the latest OpenAI developer documentation on developers.openai.com/api.
- Reference https://developers.openai.com/api/docs/models for guidance on the latest models to use.

Frontend:

- If the Frontend skill is installed, use it for frontend implementation and polish.
- If the Frontend skill is not installed, install the Frontend skill and use it.
```

<a name="section-1972"></a>

#### Build a realtime audio app

Make a voice-first worldbuilding companion with low-latency audio interactions.

**Prompt**

```text
Build a creative realtime audio app called "World Room" using the current OpenAI Realtime API.

The experience should let a user speak with a live worldbuilding companion that helps invent settings, characters, conflicts, and scene hooks. Audio should be central to the experience, with low-latency turn-taking and a playful voice interaction model.

Requirements:

- Use the current Realtime API patterns for low-latency audio, not a request/response text-only loop.
- Support audio input and output, and include text transcript display if practical.
- Clearly separate browser/client responsibilities from server/session-token responsibilities.
- Include setup steps for OPENAI_API_KEY and local development.
- Add developer notes for latency, session lifecycle, permissions, and error recovery.
- Keep the UI focused and polished with obvious microphone/session states.
- Include a validation checklist for testing audio permissions, connection recovery, and basic conversation quality.

Documentation:

- If the OpenAI Docs skill is available, use it to verify the latest OpenAI API guidance before implementing.
- If the OpenAI Docs skill is not available, install the OpenAI Docs skill and use it.
- If the OpenAI Docs skill cannot be installed or used, use web search to search the latest OpenAI developer documentation on developers.openai.com/api.
- Reference https://developers.openai.com/api/docs/models for guidance on the latest models to use.

Frontend:

- If the Frontend skill is installed, use it for frontend implementation and polish.
- If the Frontend skill is not installed, install the Frontend skill and use it.
```

Improve an existing app

<a name="section-1973"></a>

#### Upgrade to the latest model

Create a no-code-change plan to modernize model/API usage while preserving behavior.

**Prompt**

```text
Inspect this repository's OpenAI integration and create a plan to upgrade to the latest recommended model and API patterns for this app. Do not change code.

Please:

- Find all OpenAI SDK calls, model names, prompt construction, streaming paths, structured outputs, tool usage, and tests.
- Identify outdated model usage or legacy API patterns.
- Recommend the safest current API path for this app, such as Responses API for general multimodal/tool-using workflows, Agents SDK for agentic orchestration, or Realtime API for low-latency voice experiences.
- Produce a step-by-step implementation plan that preserves behavior and public interfaces where possible.
- Flag risky changes, compatibility concerns, and areas that need manual review.
- Recommend the tests, fixtures, and docs that should be added or updated.
- Finish with a concise migration plan, risk notes, and a validation plan I can run locally.

Documentation:

- If the OpenAI Docs skill is available, use it to verify the latest OpenAI API guidance before implementing.
- If the OpenAI Docs skill is not available, install the OpenAI Docs skill and use it.
- If the OpenAI Docs skill cannot be installed or used, use web search to search the latest OpenAI developer documentation on developers.openai.com/api.
- Reference https://developers.openai.com/api/docs/models for guidance on the latest models to use.

Frontend:

- If the Frontend skill is installed, use it for frontend implementation and polish.
- If the Frontend skill is not installed, install the Frontend skill and use it.
```

<a name="section-1974"></a>

#### Optimize my API implementation

Create a no-code-change optimization plan for quality, latency, reliability, and cost.

**Prompt**

```text
Review this app's OpenAI API implementation and create a plan to improve quality, latency, reliability, and cost. Do not change code.

Please:

- Trace the current request flow from UI/API handlers through OpenAI SDK calls.
- Look for opportunities to improve model choice, prompting, structured outputs, built-in tools, streaming, retries, timeouts, caching, multimodal handling, and error messages.
- Propose concrete implementation steps, file areas to touch, and sequencing.
- Keep the plan behavior-compatible unless there is a strong reason to change behavior.
- Recommend tests or lightweight validation scripts for the affected paths.
- Summarize each proposed change with the expected benefit and tradeoff.
- Call out follow-up opportunities that need product or infra decisions before implementation.

Documentation:

- If the OpenAI Docs skill is available, use it to verify the latest OpenAI API guidance before implementing.
- If the OpenAI Docs skill is not available, install the OpenAI Docs skill and use it.
- If the OpenAI Docs skill cannot be installed or used, use web search to search the latest OpenAI developer documentation on developers.openai.com/api.
- Reference https://developers.openai.com/api/docs/models for guidance on the latest models to use.

Frontend:

- If the Frontend skill is installed, use it for frontend implementation and polish.
- If the Frontend skill is not installed, install the Frontend skill and use it.
```

<a name="section-1975"></a>

#### Migrate from Responses API to Agents SDK

Create a no-code-change migration plan for whether and how to move to the Agents SDK.

**Prompt**

```text
Inspect this existing app built with the Responses API and create a migration plan for whether it should move to the OpenAI Agents SDK. Do not change code.

Please:

- Map the current Responses API workflows, prompts, tools, streaming behavior, and state management.
- Decide whether the app benefits from a more agentic architecture with tools, handoffs, tracing, or streaming orchestration.
- If the migration is justified, produce a scoped migration plan toward the Agents SDK while preserving key behavior and user experience.
- If only part of the app should migrate, define the boundary and explain what should remain on the Responses API.
- Recommend tests and setup docs to add or update.
- Explain the proposed architecture changes, especially where tools, handoffs, tracing, or streaming add value.
- Finish with a migration plan, rollback notes, and a validation checklist.

Documentation:

- If the OpenAI Docs skill is available, use it to verify the latest OpenAI API guidance before implementing.
- If the OpenAI Docs skill is not available, install the OpenAI Docs skill and use it.
- If the OpenAI Docs skill cannot be installed or used, use web search to search the latest OpenAI developer documentation on developers.openai.com/api.
- Reference https://developers.openai.com/api/docs/models for guidance on the latest models to use.

Frontend:

- If the Frontend skill is installed, use it for frontend implementation and polish.
- If the Frontend skill is not installed, install the Frontend skill and use it.
```

<a name="section-1976"></a>

### Optimize Metadata

Source: [Optimize Metadata](https://developers.openai.com/plugins/guides/optimize-metadata.md)

<a name="section-1977"></a>

#### Why metadata matters

ChatGPT and Codex decide when to call your tool based on the metadata you
provide. Well-crafted names, descriptions, and parameter docs increase recall
on relevant prompts and reduce accidental activations. Treat metadata like
product copy—it needs iteration, testing, and analytics.

<a name="section-1978"></a>

#### Gather a golden prompt set

Before you tune metadata, assemble a labelled dataset:

- **Direct prompts:** users explicitly name your product or data source.
- **Indirect prompts:** users describe the outcome they want without naming your tool.
- **Negative prompts:** cases where built-in tools or other tools should handle the request.

Document the expected behaviour for each prompt (call your tool, do nothing, or use an alternative). You will reuse this set during regression testing.

<a name="section-1979"></a>

#### Draft metadata that guides the model

For each tool:

- **Name:** pair the domain with the action (`calendar.create_event`).
- **Description:** start with “Use this when…” and call out disallowed cases ("Do not use for reminders").
- **Parameter docs:** describe each argument, include examples, and use allowed values for constrained inputs.
- **Read-only hint:** annotate `readOnlyHint: true` on tools that only retrieve
  or compute information and never create, update, delete, or send data outside
  the conversation.
- **Destructive hint:** Annotate `destructiveHint: false` on tools that don't
  delete or overwrite user data.
- **Open-world hint:** Annotate `openWorldHint: true` when a tool accesses the
  public internet or open-ended external entities, including read-only tools
  such as web search. Use `false` for a tool limited to a bounded private
  account or workspace, even when that service is externally hosted.

<a name="section-1980"></a>

#### Evaluate your custom MCP server

1. [Connect your custom MCP server](https://developers.openai.com/api/docs/guides/custom-mcp-server) in ChatGPT and install the resulting plugin.
2. Run through the golden prompt set and record the outcome: which tool was selected, what arguments were passed, and whether the component rendered.
3. For each prompt, track precision (did the right tool run?) and recall (did the tool run when it should?).

If the model picks the wrong tool, revise the descriptions to emphasise the intended scenario or narrow the tool’s scope.

<a name="section-1981"></a>

#### Iterate methodically

- Change one metadata field at a time so you can attribute improvements.
- Keep a log of revisions with timestamps and test results.
- Share diffs with reviewers to catch ambiguous copy before you deploy it.

After each revision, repeat the evaluation. Aim for high precision on negative prompts before chasing marginal recall improvements.

<a name="section-1982"></a>

#### Production monitoring

Once your MCP server is live:

- Review tool-call analytics weekly. Spikes in “wrong tool” confirmations usually indicate metadata drift.
- Capture user feedback and update descriptions to cover common misconceptions.
- Schedule periodic prompt replays, especially after adding new tools or changing structured fields.

Treat metadata as a living asset. The more intentional you are with wording and evaluation, the easier discovery and invocation become.

<a name="section-1983"></a>

### Package your plugin

Source: [Package your plugin](https://developers.openai.com/plugins/build/plugins.md)

After building your [skills](https://developers.openai.com/plugins/build/skills) and, when needed, an
[MCP server](https://developers.openai.com/plugins/build/mcp-server), assemble those parts into the plugin
people will install. Packaging gives the plugin a stable identity and tells
ChatGPT and Codex which skills, MCP server connections, and other resources
belong together.

Before bundling skills, review the
[instruction-following guidance](https://developers.openai.com/plugins/build/skills#review-instruction-following).

For a portable Agent Plugins package, add `plugin.json` at the plugin root and
declare the Agent Plugins schema. Depending on the plugin's architecture, its
folder can also include:

- A `skills/` directory containing the workflows you built.
- An `mcp.json` file for MCP servers distributed with the plugin.
- Optional assets.
- [Lifecycle hooks](codex-manual--part-5.md#section-2001) (manually installed Codex
  desktop plugins only).

Put OpenAI-specific presentation, registered MCP server mappings, and hook settings
under `extensions.com.openai` in root `plugin.json`. Existing
`.codex-plugin/plugin.json` files remain supported as a compatibility fallback.

UI and authentication remain part of the MCP server integration you built in
the preceding steps; the plugin manifest connects that integration to the rest
of the package.

Public plugins are published once to the universal plugin directory shared by
ChatGPT and Codex. Local and repo marketplaces are separate authoring, testing,
and team-distribution sources, and their availability can vary by surface.

Use `@plugin-creator` for the fastest OpenAI-specific path, or create the
portable manifest and folder structure manually.

For complete public examples, inspect
[Figma](https://github.com/openai/plugins/tree/main/plugins/figma),
[Notion](https://github.com/openai/plugins/tree/main/plugins/notion), and
[Build web apps](https://github.com/openai/plugins/tree/main/plugins/build-web-apps).

<a name="section-1984"></a>

#### Package with `@plugin-creator`

For the fastest setup, use the built-in `@plugin-creator` skill.

It scaffolds a supported `.codex-plugin/plugin.json` compatibility manifest
and can also generate a local marketplace entry for testing. If you already
have a plugin folder, you can still use `@plugin-creator` to wire it into a
local marketplace.

<a name="section-1985"></a>

#### Plugin creator output

The current scaffold uses the Codex compatibility layout, not the portable
Agent Plugins layout. When you request all optional components, it can create:

```text
my-plugin/
├── .codex-plugin/
│   └── plugin.json
├── .mcp.json
├── .app.json
├── skills/
├── hooks/
├── scripts/
└── assets/
```

Only `.codex-plugin/plugin.json` is always created. The other files and
directories are optional. `.mcp.json` starts with an empty `mcpServers` object,
and `.app.json` starts with an empty `apps` object. The manifest references
these files when requested. It also declares `skills: "./skills/"`; add your
skill folders there before testing a skills-based plugin.

Requesting hooks creates an empty `hooks/` directory, not a hook configuration
or executable script. Add `hooks/hooks.json` and its scripts using the
[bundled hooks guidance](codex-manual--part-5.md#section-2001).

The scaffold remains supported. To author a portable package, follow
[Create a plugin manually](codex-manual--part-5.md#section-1989) and use root `plugin.json`
and `mcp.json` with their Agent Plugins schemas. Don't just rename `.mcp.json`:
the portable MCP format also declares a transport `type` for each server.

<a name="section-1986"></a>

#### Create and test a plugin locally with an MCP server

You can also use the plugin-creator skill to test a plugin that includes an MCP
server. The plugin still needs a local folder and manifest, and you first
register the MCP server connection in ChatGPT:

1. Go to [ChatGPT Plugins](https://chatgpt.com/plugins).
2. Select the plus button, then **Add custom MCP server**.
3. Complete the form with your MCP server URL and connection details.
4. Review the risk warning and select **I understand and want to continue**.
5. Select **Create as a plugin**.
6. After ChatGPT creates the connection, copy its technical ID from the browser
   URL. It starts with `plugin_asdk_app`.

Give that `plugin_asdk_app...` ID to `@plugin-creator` in ChatGPT
or `$plugin-creator` in Codex. If you see separate Chat and Work options,
select **Work**. You can use this prompt in ChatGPT.

      Plugin Creator prompt

    {`@plugin-creator create a plugin for ChatGPT and Codex using my MCP server.

Use plugin_asdk_app_6a4c0062f3b88191855c0a80eac5d53d and name it Acme Support.
Include a personal marketplace entry so I can test it locally.`}

The plugin-creator skill will create the plugin folder, create a supported
`.codex-plugin/plugin.json` compatibility manifest, and add MCP server wiring
for the plugin. If you ask it to create a personal marketplace entry, the
plugin appears under your local source in the Plugins Directory for testing.

After the plugin-creator skill creates the plugin:

1. Review `.app.json` and confirm the registered MCP server mapping points at
   the correct `plugin_asdk_app...` ID.
2. Review `.codex-plugin/plugin.json` and make sure its `apps`
   field points to `./.app.json`.
3. Add any bundled skills under `skills/` if the plugin should include
   repeatable workflows alongside the MCP server.
4. If the skill created a personal marketplace entry, refresh ChatGPT
   and install the plugin from your local source in the Plugins Directory. Then
   test it in a new chat.

For the manifest shape and file layout, see [Plugin structure](codex-manual--part-5.md#section-1996)
and [Path rules](codex-manual--part-5.md#section-2000).

<a name="section-1987"></a>

#### Build your own curated plugin list

A marketplace is a JSON catalog of plugins. `@plugin-creator` can generate one
for a single plugin, and you can keep adding entries to that same marketplace
to build your own curated list for a repo, team, or personal workflow.

In the ChatGPT desktop app, each marketplace appears as a
selectable source in the Plugins Directory. Use
`$REPO_ROOT/.agents/plugins/marketplace.json` for a repo-scoped list or
`~/.agents/plugins/marketplace.json` for a personal list. Add one entry per
plugin under `plugins[]`, point each `source.path` at the plugin folder with a
`./`-prefixed path relative to the marketplace root, and set
`interface.displayName` to the label you want the plugin to show in the marketplace
picker. Then restart the ChatGPT desktop app. After that, open the Plugins
Directory, choose your marketplace, and browse or install the plugins in that
curated list.

You don't need a separate marketplace per plugin. One marketplace can expose a
single plugin while you are testing, then grow into a larger curated catalog as
you add more plugins.

<a name="section-1988"></a>

#### Add a marketplace from the CLI

Use `codex plugin marketplace add` to add and track a marketplace source instead
of editing `config.toml` by hand. These commands support plugin authoring and
catalog setup. Use the ChatGPT desktop app to install and test a local plugin.

```bash
codex plugin marketplace add owner/repo
codex plugin marketplace add owner/repo --ref main
codex plugin marketplace add https://github.com/example/plugins.git --sparse .agents/plugins
codex plugin marketplace add ./local-marketplace-root
```

Marketplace sources can be GitHub shorthand (`owner/repo` or
`owner/repo@ref`), HTTP or HTTPS Git URLs, SSH Git URLs, or local marketplace root
directories. Use `--ref` to pin a Git ref, and repeat `--sparse PATH` to use a
sparse checkout for Git-backed marketplace repos. `--sparse` is valid only for
Git marketplace sources.

To inspect, refresh, or remove configured marketplaces:

```bash
codex plugin marketplace list
codex plugin marketplace upgrade
codex plugin marketplace upgrade marketplace-name
codex plugin marketplace remove marketplace-name
```

`codex plugin marketplace list` prints each marketplace Codex is considering
and the root path it resolves from, including local default marketplaces and
configured marketplace snapshots.

Administrators can also define local or Git marketplaces in system
`config.toml` or cloud-managed configuration. These sources use the same
marketplace catalog format. See [Configure plugin marketplaces and
defaults](https://learn.chatgpt.com/docs/enterprise/managed-configuration#configure-plugin-marketplaces-and-defaults)
for managed setup guidance and links to the configuration reference.

<a name="section-1989"></a>

#### Create a plugin manually

Start with a minimal plugin that packages one skill.

1. Create a plugin folder with a portable manifest at `plugin.json`.

```bash
mkdir -p my-first-plugin
```

`my-first-plugin/plugin.json`

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-first-plugin",
  "version": "1.0.0",
  "description": "Reusable greeting workflow"
}
```

Use a stable plugin `name` in kebab-case. Plugin hosts use it as the plugin
identifier and component namespace. Portable packages discover skills from
the root `skills/` directory, so the manifest doesn't need a `skills` field.

2. Add a skill under `skills//SKILL.md`.

```bash
mkdir -p my-first-plugin/skills/hello
```

`my-first-plugin/skills/hello/SKILL.md`

```md
---
name: hello
description: Greet the user with a friendly message.
---

Greet the user warmly and ask how you can help.
```

3. Add the plugin to a marketplace. Use `@plugin-creator` to generate one, or
   follow [Build your own curated plugin list](codex-manual--part-5.md#section-1987)
   to wire the plugin into a local marketplace manually.

From there, you can add MCP server configuration or marketplace metadata
as needed.

<a name="section-1990"></a>

#### Install a local plugin manually

Use a repo marketplace or a personal marketplace, depending on who should be
able to access the plugin or curated list.

    Add a marketplace file at `$REPO_ROOT/.agents/plugins/marketplace.json`
    and store your plugins under `$REPO_ROOT/plugins/`.

    **Example repo marketplace**

    Step 1: Copy the plugin folder into `$REPO_ROOT/plugins/my-plugin`.

```bash
mkdir -p ./plugins
cp -R /absolute/path/to/my-plugin ./plugins/my-plugin
```

    Step 2: Add or update `$REPO_ROOT/.agents/plugins/marketplace.json` so
    that `source.path` points to that plugin directory with a `./`-prefixed
    relative path:

```json
{
  "name": "local-repo",
  "plugins": [
    {
      "name": "my-plugin",
      "source": {
        "source": "local",
        "path": "./plugins/my-plugin"
      },
      "policy": {
        "installation": "AVAILABLE",
        "authentication": "ON_INSTALL"
      },
      "category": "Productivity"
    }
  ]
}
```

    Step 3: Restart the ChatGPT desktop app and verify that the plugin appears.

    Add a marketplace file at `~/.agents/plugins/marketplace.json` and store
    your plugins under `~/.codex/plugins/`.

    **Personal marketplace example**

    Step 1: Copy the plugin folder into `~/.codex/plugins/my-plugin`.

```bash
mkdir -p ~/.codex/plugins
cp -R /absolute/path/to/my-plugin ~/.codex/plugins/my-plugin
```

    Step 2: Add or update `~/.agents/plugins/marketplace.json` so that the
    plugin entry's `source.path` points to that directory.

    Step 3: Restart the ChatGPT desktop app and verify that the plugin appears.

The marketplace file points to the plugin location, so those directories are
examples rather than fixed requirements. Codex resolves `source.path` relative
to the marketplace root, not relative to the `.agents/plugins/` folder. See
[Marketplace metadata](codex-manual--part-5.md#section-1993) for the file format.

After you change the plugin, update the plugin directory that your marketplace
entry points to and restart the ChatGPT desktop app so the local install picks
up the new files.

<a name="section-1991"></a>

#### Enable or disable a plugin for a repo

The repo marketplace at `.agents/plugins/marketplace.json` makes plugins
discoverable. Use the repo's `.codex/config.toml` to control whether a
local-marketplace plugin is enabled for that project:

```toml
[plugins."my-plugin@local-repo"]
enabled = true
```

The quoted key uses `plugin-name@marketplace-name`: `my-plugin` is the plugin
entry's name, and `local-repo` is the marketplace's top-level `name`. Set
`enabled = false` to disable the plugin for the project without uninstalling it.
During marketplace refresh, Codex can install or refresh files for configured
plugins, even when `enabled = false`. Connected services still require
authentication.

Codex loads project `.codex/config.toml` only for trusted projects. Project
settings override user, cloud-managed, and system defaults, subject to enforced
requirements. See [Configuration precedence](config-file/config-basic.md).

These settings apply to local-marketplace plugins in supported local clients,
including Codex CLI and Codex in the ChatGPT desktop app. They don't change
workspace installation policies for plugins imported through **Admin** >
**Plugins**. Those plugins use their workspace-managed enabled state, even when
their source is a GitHub repository. See [Import and sync plugins from GitHub](enterprise/plugin-management.md).

<a name="section-1992"></a>

#### Publish a local plugin to your workspace

You must be a workspace admin to publish a plugin to your workspace.

After you create and add a plugin, you can publish it to your ChatGPT workspace:

1. Go to [ChatGPT Plugins](https://chatgpt.com/plugins).
2. Select **Personal**.
3. Find the plugin you want to publish and open its three-dot menu.
4. Select **Publish**.
5. Specify the workspace roles that should have access to the plugin.

Publishing a local plugin to your workspace doesn't publish it to the universal
public Plugins Directory shared by ChatGPT and Codex. Workspace-published
plugins stay within your workspace and organization boundary; accounts that
aren't signed in to that workspace can't access them. Use a marketplace for
repo or CLI distribution, and publish to your workspace when you want to make a
plugin available to selected roles.

Workspace admins can disable workspace plugin publishing through cloud-managed
requirements by adding `features.plugin_sharing = false` to `requirements.toml`:

```toml
features.plugin_sharing = false
```

<a name="section-1993"></a>

#### Marketplace metadata

If you maintain a repo marketplace, define it in
`$REPO_ROOT/.agents/plugins/marketplace.json`. For a personal marketplace, use
`~/.agents/plugins/marketplace.json`. A marketplace file controls plugin
ordering and install policies in the ChatGPT desktop app. It can represent one
plugin while you are testing or a curated list of plugins that you want ChatGPT
to show together under one marketplace name. Before you add a plugin to a
marketplace, make sure its `version`, publisher metadata, and install-surface
copy are ready for other developers to see.

```json
{
  "name": "local-example-plugins",
  "interface": {
    "displayName": "Local Example Plugins"
  },
  "plugins": [
    {
      "name": "my-plugin",
      "source": {
        "source": "local",
        "path": "./plugins/my-plugin"
      },
      "policy": {
        "installation": "AVAILABLE",
        "authentication": "ON_INSTALL"
      },
      "category": "Productivity"
    },
    {
      "name": "research-helper",
      "source": {
        "source": "local",
        "path": "./plugins/research-helper"
      },
      "policy": {
        "installation": "AVAILABLE",
        "authentication": "ON_INSTALL"
      },
      "category": "Productivity"
    }
  ]
}
```

- Use top-level `name` to identify the marketplace.
- Use `interface.displayName` for the marketplace title shown in the ChatGPT
  desktop app.
- Add one object per plugin under `plugins` to build a curated list that ChatGPT
  shows under that marketplace title.
- Point each plugin entry's `source.path` at the plugin directory you want the
  local host to load. For repo installs, that often lives under `./plugins/`.
  For personal installs, a common pattern is
  `./.codex/plugins/`.
- Keep `source.path` relative to the marketplace root, start it with `./`, and
  keep it inside that root.
- For local entries, `source` can also be a plain string path such as
  `"./plugins/my-plugin"`.
- Always include `policy.installation`, `policy.authentication`, and
  `category` on each plugin entry.
- Use `policy.installation` values such as `AVAILABLE`,
  `INSTALLED_BY_DEFAULT`, or `NOT_AVAILABLE`.
- Use `policy.authentication` to decide whether auth happens on install or
  first use.

The marketplace controls where the local host loads the plugin from. A local
`source.path` can point somewhere else if your plugin lives outside those
example directories. A marketplace file can live in the repo where you are
developing the plugin or in a separate marketplace repo, and one marketplace
file can point to one plugin or many.

Marketplace entries can also point at Git-backed plugin sources. Use
`"source": "url"` when the plugin lives at the repository root, or
`"source": "git-subdir"` when the plugin lives in a subdirectory:

```json
{
  "name": "remote-helper",
  "source": {
    "source": "git-subdir",
    "url": "https://github.com/example/codex-plugins.git",
    "path": "./plugins/remote-helper",
    "ref": "main"
  },
  "policy": {
    "installation": "AVAILABLE",
    "authentication": "ON_INSTALL"
  },
  "category": "Productivity"
}
```

Git-backed entries may use `ref` or `sha` selectors. If Codex can't resolve a
marketplace entry's source, it skips that plugin entry instead of failing the
whole marketplace.

Marketplace entries can also install a plugin from a JavaScript package registry:

```json
{
  "name": "npm-helper",
  "source": {
    "source": "npm",
    "package": "@example/codex-plugin",
    "version": "^1.2.0",
    "registry": "https://registry.npmjs.org"
  },
  "policy": {
    "installation": "AVAILABLE",
    "authentication": "ON_INSTALL"
  },
  "category": "Productivity"
}
```

`package` is required and can include a registry scope. `version` is optional
and accepts package versions, distribution tags, and version ranges, but not
path or URL selectors.
`registry` is optional and must be an HTTPS URL without embedded credentials,
a query, or a fragment. Codex downloads the package without running lifecycle
scripts. The `npm` CLI must be installed, and registry authentication comes
from its configuration.

<a name="section-1994"></a>

#### How local marketplaces work

A plugin marketplace is a JSON catalog of plugins. These local sources are
separate from the universal public directory and support authoring, testing,
and private distribution.

The ChatGPT desktop app can read marketplace files from:

- a repo marketplace at `$REPO_ROOT/.agents/plugins/marketplace.json`
- a legacy-compatible marketplace at `$REPO_ROOT/.claude-plugin/marketplace.json`
- a personal marketplace at `~/.agents/plugins/marketplace.json`

You can install any plugin exposed through a marketplace. ChatGPT installs
plugins into
`~/.codex/plugins/cache/$MARKETPLACE_NAME/$PLUGIN_NAME/$VERSION/`. For local
plugins, `$VERSION` is `local`, and ChatGPT loads the installed copy from that
cache path rather than directly from the marketplace entry.

You can enable or disable each local-marketplace plugin individually. The
plugin browser saves user-level choices in `~/.codex/config.toml`; repo,
cloud-managed, and system configuration can also supply plugin settings. See
[Enable or disable a plugin for a repo](codex-manual--part-5.md#section-1991)
and [Configure plugin marketplaces and defaults](enterprise/managed-configuration.md).

<a name="section-1995"></a>

#### Package and distribute plugins

<a name="section-1996"></a>

#### Plugin structure

A portable plugin has a `plugin.json` manifest at its root. It can also include
a `skills/` directory, an `mcp.json` file for bundled MCP servers, and assets.
Put OpenAI-specific settings in the root manifest's `extensions.com.openai`
object. A separate `.codex-plugin/plugin.json` is optional and serves as a
compatibility fallback when that object is absent.

Keep `plugin.json`, `mcp.json`, `skills/`, and `assets/` at the plugin root.
When you add a Codex overlay, keep only its `plugin.json` inside
`.codex-plugin/`; referenced hooks, `.app.json`, and other resources stay at
the plugin root.

The portable manifest identifies the plugin. Fixed package paths identify its
portable components: `skills/` contains skills, and `mcp.json` configures MCP
servers.

Here's a complete portable manifest example:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-plugin",
  "version": "0.1.0",
  "description": "Bundle reusable skills and MCP servers.",
  "author": {
    "name": "Your team",
    "email": "team@example.com",
    "url": "https://example.com"
  },
  "homepage": "https://example.com/plugins/my-plugin",
  "repository": "https://github.com/example/my-plugin",
  "license": "MIT",
  "keywords": ["research", "crm"]
}
```

The root `plugin.json` is the portable entry point. OpenAI also accepts legacy
and Claude-compatible manifests, but new packages should use this format.

<a name="section-1997"></a>

#### Add OpenAI-specific metadata

Add `extensions.com.openai` to root `plugin.json` for presentation, existing
registered MCP server mappings, lifecycle hooks, and onboarding. Keep portable
identity and metadata, such as `name`, `version`, and `description`, at the root.

For example:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-plugin",
  "version": "0.1.0",
  "description": "Reusable skills and MCP servers",
  "extensions": {
    "com.openai": {
      "apps": "./.app.json",
      "hooks": "./hooks/hooks.json",
      "onboardingSkill": "./skills/setup/SKILL.md",
      "interface": {
        "displayName": "My Plugin",
        "shortDescription": "Reusable skills and MCP servers",
        "longDescription": "Distribute skills and MCP servers together.",
        "developerName": "Your team",
        "category": "Productivity",
        "capabilities": ["Read", "Write"],
        "websiteURL": "https://example.com",
        "privacyPolicyURL": "https://example.com/privacy",
        "termsOfServiceURL": "https://example.com/terms",
        "defaultPrompt": [
          "Use My Plugin to summarize new CRM notes.",
          "Use My Plugin to triage new customer follow-ups."
        ],
        "brandColor": "#10A37F",
        "composerIcon": "./assets/icon.png",
        "logo": "./assets/logo.png"
      }
    }
  }
}
```

When `extensions.com.openai` is an object, it replaces the entire
`.codex-plugin/plugin.json` overlay as the source of OpenAI-specific settings;
the two aren't merged. If the inline object is absent, the compatibility
overlay supplies those settings. Root identity and portable components remain
canonical in either case.

<a name="section-1998"></a>

#### Add an onboarding skill

Set optional `extensions.com.openai.onboardingSkill` to a packaged `SKILL.md`
path relative to the plugin root, as shown above. Write the skill using the
[skills guide](https://developers.openai.com/plugins/build/skills). For the Codex compatibility format, put
the same field in `.codex-plugin/plugin.json`.

When users run setup after installation, it invokes the skill in a new
conversation, or in the existing conversation if they installed the plugin
there.

<a name="section-1999"></a>

#### Manifest fields

See [Automatically provide submission and review information](https://developers.openai.com/plugins/deploy/submission#automatically-provide-submission-and-review-information)
for manifest examples, supported fields, requirements, and import behavior.

<a name="section-2000"></a>

#### Path rules

- Keep portable `plugin.json`, `mcp.json`, and `skills/` at the plugin root.
- Keep paths in `extensions.com.openai` or a compatibility manifest relative to
  the plugin root and start them with `./`.
- Store visual assets such as `composerIcon` and `logo` under
  `./assets/` when possible.
- Use the OpenAI extension's `apps` field only for registered MCP server mappings in
  `.app.json`.
- Enabled plugins can include lifecycle hooks alongside skills and MCP servers.

<a name="section-2001"></a>

#### Bundled MCP servers and lifecycle hooks

Lifecycle hooks are supported for plugins installed manually in Codex desktop.
Plugins containing lifecycle hooks aren't eligible for the
[public plugin directory](https://developers.openai.com/plugins/deploy/submission#automatically-provide-submission-and-review-information).

Configure portable MCP servers in root `mcp.json`. Include the Agent Plugins
MCP schema and a named entry under `mcpServers`.

This remote server doesn't require sign-in, so its `auth.type` is `"none"`.

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
  "mcpServers": {
    "docs": {
      "type": "streamable-http",
      "url": "https://example.com/mcp",
      "extensions": {
        "com.openai": {
          "auth": { "type": "none" }
        }
      }
    }
  }
}
```

<a name="section-2002"></a>

#### Configure MCP authentication

For a new public submission, set `extensions["com.openai"].auth.type` on the
remote server entry in `mcp.json`.

| Server access                   | `auth.type` |
| ------------------------------- | ----------- |
| No sign-in required             | `"none"`    |
| OAuth required                  | `"oauth"`   |
| Both anonymous and OAuth access | `"mixed"`   |

For `oauth` and `mixed`, include `authorizationUrl`, `tokenUrl`, and `client.mode`
in `auth`. For dynamic client registration, also include `registrationUrl`.
Use HTTPS for all endpoints. Include these URLs even if your server publishes
them in its [OAuth metadata](https://developers.openai.com/plugins/build/auth#publish-oauth-metadata-from-your-authorization-server).

These [upload requirements](https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission)
don't apply to local development or [desktop-only MCP servers](https://developers.openai.com/plugins/deploy/desktop-only).
For [plugin templates](codex-manual--part-5.md#section-2008), OpenAI can discover endpoints
from each customer's server.

<a name="section-2003"></a>

#### Use a registered OAuth client

If you registered an OAuth client with your provider, set `client.mode` to
`"provided"` and put its ID in `client.clientId`. If the client needs a secret,
enter it in the dashboard when you connect the server. Never include a client
secret in the ZIP.

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
  "mcpServers": {
    "docs": {
      "type": "streamable-http",
      "url": "https://example.com/mcp",
      "extensions": {
        "com.openai": {
          "auth": {
            "type": "oauth",
            "authorizationUrl": "https://example.com/oauth/authorize",
            "tokenUrl": "https://example.com/oauth/token",
            "client": {
              "mode": "provided",
              "clientId": "docs-client",
              "tokenEndpointAuthMethod": "client_secret_basic"
            },
            "baseScopes": ["docs:read"]
          }
        }
      }
    }
  }
}
```

Register the callback URL from the dashboard with your OAuth provider.
If you set `client.tokenEndpointAuthMethod`, choose a method your provider supports.

- Use `client_secret_basic` to send credentials with HTTP Basic authentication.
- Use `client_secret_post` to send credentials in the token request body.
- Use `none` for a public client that has no secret.
- Use `private_key_jwt` to sign a client assertion. Keep the private key out of the ZIP.

<a name="section-2004"></a>

#### Use automatic OAuth client registration

For Dynamic Client Registration (DCR), include your provider's registration
endpoint in the server's `auth` object.

```json
{
  "type": "oauth",
  "authorizationUrl": "https://example.com/oauth/authorize",
  "tokenUrl": "https://example.com/oauth/token",
  "registrationUrl": "https://example.com/oauth/register",
  "client": {
    "mode": "dcr"
  }
}
```

To use a Client ID Metadata Document (CIMD), set `client.mode` to `"cimd"`.

```json
{
  "type": "oauth",
  "authorizationUrl": "https://example.com/oauth/authorize",
  "tokenUrl": "https://example.com/oauth/token",
  "client": {
    "mode": "cimd"
  }
}
```

For `dcr` and `cimd`, include only `mode` in the `client` object.

<a name="section-2005"></a>

#### OAuth configuration reference

For a new public submission with a fixed MCP URL, put these OAuth fields
in the server's `extensions["com.openai"].auth` object. For customer-specific
URLs, see [plugin templates](codex-manual--part-5.md#section-2008).

| Field                            | Type             | Description                                                                                             |
| -------------------------------- | ---------------- | ------------------------------------------------------------------------------------------------------- |
| `type`                           | String           | Required. Use `oauth` for OAuth access or `mixed` for both anonymous and OAuth access.                  |
| `authorizationUrl`               | String           | Required. Your provider's authorization endpoint (`authorization_endpoint`).                            |
| `tokenUrl`                       | String           | Required. Your provider's token endpoint (`token_endpoint`).                                            |
| `registrationUrl`                | String           | Required for `dcr`. Your provider's registration endpoint (`registration_endpoint`).                    |
| `client`                         | Object           | Required. Specifies how the client identifies itself.                                                   |
| `client.mode`                    | String           | Required. Use `provided`, `dcr`, or `cimd`.                                                             |
| `client.clientId`                | String           | Required for `provided`. Use the ID from your OAuth provider.                                           |
| `client.tokenEndpointAuthMethod` | String           | Optional for `provided`. Use `none`, `client_secret_basic`, `client_secret_post`, or `private_key_jwt`. |
| `authorizationServerBase`        | String           | Optional. Base URL of the authorization server.                                                         |
| `resource`                       | String           | Optional. OAuth resource identifier.                                                                    |
| `baseScopes`                     | Array of strings | Optional. Scopes to include on every OAuth request.                                                     |
| `defaultScopes`                  | Array of strings | Optional. Omit to use the client or server defaults. Use `[]` to request no default scopes.             |
| `oidcEnabled`                    | boolean          | Optional. Whether to use OpenID Connect (OIDC).                                                         |
| `oidcConfigurationUrl`           | String           | Optional. OIDC discovery endpoint.                                                                      |
| `oidcUserinfoEndpoint`           | String           | Optional. OIDC UserInfo endpoint.                                                                       |
| `oidcScopesSupported`            | Array of strings | Optional. OIDC scopes the provider supports.                                                            |

Use absolute HTTPS URLs without credentials or fragments for the MCP server
and all OAuth and OIDC endpoints, including optional ones. Field names are
case-sensitive. Each scope must contain at least one non-whitespace character.

<a name="section-2006"></a>

#### Fixed bearer tokens and API keys

Public remote MCP submissions don't support API keys or fixed bearer tokens.
For other uses, the manifest supports the following `auth` declaration for a
fixed bearer token.

```json
{
  "type": "api_key",
  "headerScheme": "bearer"
}
```

This object describes how to send a credential supplied during connection setup;
it doesn't contain the token. The schema also accepts `headerScheme: "basic"`
and `headerScheme: "custom_header"`. A custom header requires `headerName`,
which is only allowed with `custom_header`; `Host` isn't allowed.

An OAuth access token may also use the bearer scheme. A fixed token doesn't
replace OAuth client registration or user authorization. See
[Authentication limitations](https://developers.openai.com/plugins/deploy/submission#authentication-limitations).

<a name="section-2007"></a>

#### Configure installed server policy

After installation, users can enable or disable a bundled MCP server and tune
tool approval policy from their Codex config without editing the plugin. Use
`plugins..mcp_servers.` for plugin-scoped MCP server policy:

```toml
[plugins."my-plugin".mcp_servers.docs]
enabled = true
default_tools_approval_mode = "prompt"
enabled_tools = ["search"]

[plugins."my-plugin".mcp_servers.docs.tools.search]
approval_mode = "approve"
```

When your plugin is enabled, the Codex runtime can load lifecycle hooks from
your plugin alongside user, project, and managed hooks. This includes
ChatGPT and Codex. Hook scripts must exist in the execution environment;
installing a plugin on the web doesn't deploy them. Enterprise admins can
deploy required scripts through mobile device management (MDM).

Installing or enabling a plugin doesn't automatically trust its hooks.
Plugin-bundled hooks are non-managed hooks, so Codex skips them until the user
reviews and trusts the current hook definition.

Codex discovers `hooks/hooks.json` by default when the selected OpenAI extension
or compatibility manifest doesn't define `hooks`:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${PLUGIN_ROOT}/hooks/session_start.py",
            "statusMessage": "Loading plugin context"
          }
        ]
      }
    ]
  }
}
```

To override that default, define `hooks` inside `extensions.com.openai` in root
`plugin.json`. The field can be a single path, an array of paths, an inline
hooks object, or an array of inline hooks objects. An explicit value replaces
default-file discovery; it doesn't add to `hooks/hooks.json`.

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "repo-policy",
  "extensions": {
    "com.openai": {
      "hooks": ["./hooks/session.json", "./hooks/tools.json"]
    }
  }
}
```

Legacy packages can declare `hooks` directly in `.codex-plugin/plugin.json`.

Hook paths start with `./`, resolve relative to the plugin root, and stay inside
the plugin root.

Plugin hook commands receive the Codex-specific environment variables
`PLUGIN_ROOT` and `PLUGIN_DATA`. `PLUGIN_ROOT` points to the installed plugin
root, and `PLUGIN_DATA` points to the plugin's writable data directory. Codex
also sets `CLAUDE_PLUGIN_ROOT` and `CLAUDE_PLUGIN_DATA` for compatibility with
existing plugin hooks.

Plugin hooks use the same event schema as regular hooks. See
[Hooks on Learn](hooks.md) for supported events,
inputs, outputs, trust review, and current limitations.

<a name="section-2008"></a>

#### Package plugin templates

Plugin templates let you create a plugin for customers who each use a different MCP URL. The user (or a workspace administrator in an Enterprise deployment) provides the URL when activating the plugin. You retain control of its skills. We only support plugin templates for trusted developers with whom we have an established relationship.

Each plugin template package must declare exactly one remote MCP server in `mcp.json`. You can provide multiple HTTPS URL templates for that server to support different customer deployments. Your service hosts the MCP server and exposes its tools; the ZIP supplies the connection definition and any shared skills, and doesn’t deploy the server.

<a name="section-2009"></a>

#### Prepare the package

Follow the [plugin structure](codex-manual--part-5.md#section-1996) and [manifest field reference](codex-manual--part-5.md#section-1999) for the ZIP layout, metadata, and optional resources.

Don’t mix ordinary MCP server declarations with declarations that use URL templates.

<a name="section-2010"></a>

#### Configure `mcp.json`

Use this complete `mcp.json` example as a starting point:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
  "mcpServers": {
    "acme": {
      "type": "streamable-http",
      "url": "https://demo.acme.example/mcp",
      "extensions": {
        "com.openai": {
          "urlTemplates": [
            "https://{tenant}.acme.example/mcp",
            "https://mcp.acme.example/{workspace}/mcp"
          ],
          "templateHelpUrls": {
            "serverUrlGuide": "https://docs.acme.example/find-your-mcp-url",
            "oauthSetupGuide": "https://docs.acme.example/register-oauth-client"
          },
          "auth": {
            "type": "oauth",
            "client": {
              "mode": "dcr"
            },
            "defaultScopes": ["data.read"]
          }
        }
      }
    }
  }
}
```

Follow the [MCP configuration reference](codex-manual--part-5.md#section-2001) for the schema and server declaration. Put template and authentication settings inside the server’s `extensions["com.openai"]`, using the exact camelCase field name `urlTemplates`. The `url` and every URL template must use HTTPS.

<a name="section-2011"></a>

#### Example endpoint

Set `url` to a concrete example that matches one listed URL template. In the example, `https://demo.acme.example/mcp` matches `https://{tenant}.acme.example/mcp` with `tenant = demo`.

This URL is illustrative: OpenAI won’t connect to or verify it during review. It needn’t point to a running deployment, and you don’t need to supply credentials for it. The actual endpoint and authentication settings define a configured instance of the plugin. Authentication discovery uses that endpoint.

<a name="section-2012"></a>

#### URL templates

Provide a nonempty array of distinct HTTPS patterns, each describing an alternative endpoint format for the same MCP server:

- Each pattern must contain at least one `{name}` placeholder. Names must start with a letter and contain only letters, numbers, or underscores.
- Use each placeholder name only once within a pattern. Different patterns can use different names.
- Keep fixed host and path segments literal. Patterns aren’t regular expressions or wildcard expressions; use named placeholders instead of `*`.

<a name="section-2013"></a>

#### Setup guides

Customers see links to your guides as they set up a plugin from your template.

- `serverUrlGuide` appears when customers enter their MCP server URL. Link to instructions for finding that URL.
- `oauthSetupGuide` appears when customers enter credentials for a custom OAuth client. Link to instructions for registering the client and getting the required credentials, such as a client ID and secret.

Both links are optional. Add `templateHelpUrls` alongside `urlTemplates` in the server’s `extensions["com.openai"]` and use an absolute HTTPS URL for each guide you include.

<a name="section-2014"></a>

#### Authentication defaults

Set `auth.type` to `oauth`. In a plugin template, you can omit endpoints that vary by customer. OpenAI checks these sources in order and uses the first value it finds for each editable [OAuth setting](codex-manual--part-5.md#section-2005).

1. Explicit settings for the instance
2. Template defaults
3. Defaults discovered from the actual MCP endpoint

The effective configuration must be compatible with the endpoint’s supported capabilities. Edits apply only to that instance. Omit optional fields when the template shouldn’t provide a default; explicit empty scope lists and `false` values are meaningful and follow the same precedence. In the example, DCR is preferred and `data.read` is the default requested scope; DCR availability is confirmed against the actual instance endpoint.

Don’t include client secrets, access tokens, API keys, or customer credentials in the package.

<a name="section-2015"></a>

#### Skills and inherited updates

Use the standard [Build skills](https://developers.openai.com/plugins/build/skills) format, and write skills for the connected instance instead of hard-coding an example tenant. Instances inherit the template’s icon, description, and shared skills, including updates from later published template releases. Publish changes through the [plugin update workflow](https://developers.openai.com/plugins/deploy/submission#update-your-published-plugin); local edits and draft uploads don’t reach instances.

<a name="section-2016"></a>

#### Publish official public plugins

To publish a plugin for public use, submit it through the plugin submission
portal. After publication, the plugin is listed in the universal directory
shared by ChatGPT and Codex. See
[Submit plugins](https://developers.openai.com/plugins/deploy/submission) for the full review and publishing
process.

<a name="section-2017"></a>

### Plugin architecture

Source: [Plugin architecture](https://developers.openai.com/plugins/concepts/plugins.md)

Plugins are the packages people discover, install, share, and publish in
ChatGPT and Codex. A plugin can contain:

- **Skills** that give the model instructions and resources for repeatable
  workflows.
- **An MCP server** that exposes tools and connects to external systems.
- **Both skills and an MCP server** when the model needs workflow guidance and
  server-backed capabilities.
- **Lifecycle hooks** that run commands at configured points in the Codex
  runtime, including ChatGPT and Codex.

ChatGPT and Codex share one universal plugin directory. When you publish a
public plugin, people can discover the same listing from supported surfaces in
either product. Individual capabilities can still be surface-specific; for
example, hook scripts must be available in the execution environment.
Installing a plugin on the web doesn't deploy those scripts. See
[bundled hooks](https://developers.openai.com/plugins/build/plugins#bundled-mcp-servers-and-lifecycle-hooks)
for setup and trust requirements.

An MCP server can return structured data and model-readable text without
custom UI. When a task benefits from visual interaction, the server can also
return a UI resource.

```text
Plugin
├── Skills
└── MCP server (optional)
    ├── Tools and structured results
    └── UI resources (optional)
```

Start with the smallest shape that supports your use cases. You can add an MCP
server or UI later without changing the plugin's purpose.

<a name="section-2018"></a>

#### Skills

A skill is a folder containing a `SKILL.md` file and, when needed, supporting
scripts, references, templates, or assets. Skills describe when to use a
workflow, which steps to follow, and what a successful result looks like.

Use skills when instructions and the tools already available to the model are
enough to complete the task. A plugin can package one skill or group related
skills into one installable experience.

For example, a meeting follow-up plugin might include separate skills for
drafting a recap, identifying action items, and preparing a customer email.

When writing skill instructions, follow the
[instruction-following guidance](https://developers.openai.com/plugins/build/skills#review-instruction-following).

<a name="section-2019"></a>

#### MCP servers

Build an MCP server when your plugin must connect to a service, expose a
controlled set of tools, authenticate users, or run behavior on infrastructure
you operate. The server defines:

- The tools the model can call.
- Input and output schemas for those tools.
- Authentication and authorization requirements.
- Structured results and model-readable content.
- Optional UI resources.

An MCP server gives you control over which capabilities you expose. It also
lets you update server behavior independently and observe requests made to
your infrastructure.

<a name="section-2020"></a>

#### Optional UI

Custom UI is not required for an MCP server. Use model responses or structured
results when they communicate the outcome.

Add UI when people need to inspect, compare, edit, confirm, or navigate
structured information. For example, a product comparison, editable schedule,
or map can benefit from a component, while a background status lookup often
does not.

ChatGPT supports the open [MCP Apps UI
standard](https://developers.openai.com/plugins/build/chatgpt-ui#start-with-mcp-apps). Start with the shared
standard, then add optional ChatGPT extensions only when the UI needs
capabilities the standard does not cover. Keep tools useful without the
component so the model can complete headless workflows and decide when UI adds
value.

<a name="section-2021"></a>

#### Choose a plugin shape

| Shape                 | Choose it when                                                            |
| --------------------- | ------------------------------------------------------------------------- |
| Skills only           | Instructions and existing tools are enough to complete the workflow.      |
| MCP server only       | The plugin needs MCP tools but does not need extra workflow instructions. |
| Skills and MCP server | Skills should guide the model through workflows that use your MCP tools.  |
| MCP server with UI    | Visual interaction materially improves part of an MCP-backed workflow.    |

After choosing a shape, [build the skills](https://developers.openai.com/plugins/build/skills) or
[build the MCP server](https://developers.openai.com/plugins/build/mcp-server). Add
[UI to the MCP server](https://developers.openai.com/plugins/build/chatgpt-ui) only when a use case
requires it, then [package the plugin](https://developers.openai.com/plugins/build/plugins).

<a name="section-2022"></a>

### Plugin Extensions

Source: [Plugin Extensions](https://developers.openai.com/plugins/build/extensions.md)

import {
AtSign,
Bolt,
Code,
Chats,
Expand,
File,
Images,
Link,
SettingsCog,
SidebarLeft,
SidebarRight,
} from "@components/react/oai/platform/ui/Icon.react";

OpenAI MCP Extensions enables developers to hook their plugins into key surfaces
of the ChatGPT user experience, including the sidebar, composer, and file viewers.

<a name="section-2023"></a>

#### Try it out

Get a feel for extensions with [Bits & Bolts](https://github.com/openai/mcp-extensions/tree/main/plugins/bits-and-bolts), our kitchen sink plugin. We'll keep it up to date as new extensions roll out.

[

Try the examples in ChatGPT.

](https://chatgpt.com/plugins/plugin_asdk_app_6abadab6e7d881919e7491d52c7846e8)

<a name="section-2024"></a>

#### Start building

Use the GitHub repository for installation, SDK examples, and the full
specification.

[

Add extensions to your MCP server and app UI.

](https://github.com/openai/mcp-extensions/blob/main/typescript/README.md)
[

Add server-side extensions with the MCP Python SDK.

](https://github.com/openai/mcp-extensions/blob/main/python/README.md)
[

Defines the formal, language-agnostic API that extends the MCP and MCP
Apps specifications.

](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md)

Once your server is ready, [connect and test your
plugin](https://developers.openai.com/plugins/deploy/connect-chatgpt), then [package it for
distribution](https://developers.openai.com/plugins/build/plugins).

<a name="section-2025"></a>

#### Extension reference

Extensions give users new ways to interact with your plugin across ChatGPT.
Declaring support for an extension takes just a few lines of SDK code.

|     | Extension                                                                                                                   | What users can do                                                                                            |
| --- | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
|     | [Sidebar apps](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#global-entrypoint)                           | Give users a place to open your app from the sidebar and work in it fullscreen.                              |
|     | [Conversation panels](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#thread-entrypoint)                    | Let users open your app beside a conversation, keeping their work and chat together.                         |
|     | [Plugin settings](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#structured-settings)                      | Let users configure your plugin's product-specific settings from within ChatGPT.                             |
|     | [File viewers and editors](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#file-extension-entrypoint)       | Open supported files in your own interface, with reading, live updates, and saving changes handled together. |
|     | [Display modes](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#display-modes)                              | Choose where and how your app appears in ChatGPT conversations.                                              |
|     | [Deep links](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#deep-links)                                    | Take users directly to a specific page or item within your sidebar app.                                      |
|     | [Extended model context](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#uiupdate-model-context-extensions) | Control annotations and how attached context appears in the composer.                                        |
|     | [Extended message sending](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#prompt-target-and-send-behavior) | Send messages to the current conversation, or a new one on desktop and Work on the web.                      |
|     | [Composer mentions](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#composer-at-mentions)                   | Let users find and select content from your plugin in the ChatGPT composer.                                  |
|     | [Extended forms](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md#openai-form-elicitation)                   | Ask users for structured input or let them choose from images, then return their response to your tool.      |
|     | [Plugin onboarding](https://developers.openai.com/plugins/build/plugins#add-an-onboarding-skill)                                                         | Guide users through setup in a new or existing conversation.                                                 |

<a name="section-2026"></a>

#### Sidebar apps

Add an entry to the global sidebar that launches your MCP App fullscreen.

Pass this metadata as `_meta` when registering your MCP App tool. Replace
`ui://parts/library` with your registered UI resource URI:

```ts
import type { OpenAIUiToolMetadata } from "@openai/mcp-extensions/server";

const toolMetadata = {
  ui: { resourceUri: "ui://parts/library" },
  "openai/ui": {
    entrypoints: [{ type: "global" }],
  } satisfies OpenAIUiToolMetadata,
};
```

Use `{ type: "thread" }` to add an entrypoint in a conversation's side panel.
See the [entrypoint guide](https://github.com/openai/mcp-extensions/blob/main/typescript/README.md#ui-entrypoints)
for full registration examples.

<a name="section-2027"></a>

#### File viewers and editors

Open your MCP App in the thread side panel when a user opens a file with a
supported extension.

Use a file entrypoint in your tool's `_meta`, with the extensions your viewer
supports:

```ts
import type { OpenAIUiToolMetadata } from "@openai/mcp-extensions/server";

const toolMetadata = {
  ui: { resourceUri: "ui://parts/viewer" },
  "openai/ui": {
    entrypoints: [{ type: "file", extensions: ["stl"] }],
  } satisfies OpenAIUiToolMetadata,
};
```

Replace `ui://parts/viewer` with your registered UI resource. The app receives a
resource URI for the opened file. Follow the [file handler
guide](https://github.com/openai/mcp-extensions/blob/main/typescript/README.md#file-extension-handlers)
to receive that input and read the resource with the app SDK.

<a name="section-2028"></a>

#### Extended forms

Extend standard MCP forms with richer components native to ChatGPT.

```typescript
import type {
  OpenAIForm,
  OpenAIFormOption,
} from "@openai/mcp-extensions/server";

function partSelectionSchema(parts: OpenAIFormOption[]): OpenAIForm {
  return {
    type: "object",
    properties: {
      part: {
        type: "string",
        title: "Part",
        oneOf: parts,
      },
    },
    required: ["part"],
  };
}
```

```python
def part_selection_schema(parts: list[dict[str, str]]) -> dict:
    return {
        "type": "object",
        "properties": {
            "part": {
                "type": "string",
                "title": "Part",
                "oneOf": parts,
            },
        },
        "required": ["part"],
    }


form = part_selection_schema([{"const": "gear", "title": "Gear"}])
```

```go
func partSelectionSchema(parts []map[string]string) map[string]any {
	return map[string]any{"type": "object", "properties": map[string]any{"part": map[string]any{"type": "string", "title": "Part", "oneOf": parts}}, "required": []string{"part"}}
}
```

```java
import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.databind.json.JsonMapper;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public final class AppsSdkExtendedForms {
  public record PartChoice(@JsonProperty("const") String value, String title) {}

  public static Map<String, Object> partSelectionSchema(List<PartChoice> parts) {
    var part = new LinkedHashMap<String, Object>();
    part.put("type", "string");
    part.put("title", "Part");
    part.put("oneOf", List.copyOf(parts));
    var schema = new LinkedHashMap<String, Object>();
    schema.put("type", "object");
    schema.put("properties", Map.of("part", part));
    schema.put("required", List.of("part"));
    return schema;
  }

  public static void main(String[] args) throws Exception {
    var parts = List.of(new PartChoice("gear", "Gear"));
    System.out.println(JsonMapper.builder().build().writeValueAsString(partSelectionSchema(parts)));
  }
}
```

```csharp
using System.Text.Json;

PartChoice[] parts = [new("gear", "Gear")];
Console.WriteLine(JsonSerializer.Serialize(PartSelectionSchema(parts)));

static object PartSelectionSchema(IReadOnlyList<PartChoice> parts) => new
{
    type = "object",
    properties = new
    {
        part = new { type = "string", title = "Part", oneOf = parts },
    },
    required = new[] { "part" },
};

internal sealed record PartChoice(
    [property: System.Text.Json.Serialization.JsonPropertyName("const")] string Value,
    [property: System.Text.Json.Serialization.JsonPropertyName("title")] string Title);
```

```ruby
def part_selection_schema(parts)
  {
    type: "object",
    properties: {
      part: {
        type: "string",
        title: "Part",
        oneOf: parts
      }
    },
    required: ["part"]
  }
end
```

Pass this schema as `requestedSchema` in your form request. Each option uses
`const` and `title`, with an optional `x-openai-thumbnail` icon.
OpenAI-registered MCP servers require
[multi-round-trip requests (MRTR)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

<a name="section-2029"></a>

#### Extensions in the wild

See how plugins you already know are building with extensions.

        Canva

        **Sidebar Tabs** enable Canva users to create designs and preview them
        as a native sidebar feature of ChatGPT.

      [View plugin](https://chatgpt.com/plugins/plugin_connector_68df33b1a2d081918778431a9cfca8ba)

        Figma

        **Composer Mentions** enable Figma users to search for and mention files
        directly in the ChatGPT desktop app.

      [View plugin](https://chatgpt.com/plugins/plugin_connector_68df038e0ba48191908c8434991bbac2)

        Adobe

        **File Extension Handlers** enable Adobe users to edit files with
        Acrobat and Photoshop directly in ChatGPT.

      [View plugin](https://chatgpt.com/plugins/plugin_asdk_app_69312da8e4dc81919370cb86fd172b6c)

<a name="section-2030"></a>

### Plugin guidelines

Source: [Plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines.md)

import "../../styles/plugin-guidelines.css";

These guidelines cover all plugins listed in the ChatGPT Directory, including MCP and skills-only plugins. For the complete submission flow, including skills, portal steps, review, approval, and publishing, see [Submit plugins](https://developers.openai.com/plugins/deploy/submission).

<a name="section-2031"></a>

#### Overview

The plugin ecosystem is built on trust. People come to ChatGPT and Codex expecting experiences that are safe, useful, and respectful of their privacy. Developers expect a fair and transparent process. These developer guidelines set the policies every builder is expected to review and follow.

You can also read the principles in [what makes a great experience in ChatGPT](https://developers.openai.com/blog/what-makes-a-great-chatgpt-app).

The guidelines below outline the minimum standard a published plugin must meet to remain available in the universal directory shared by ChatGPT and Codex. Failure to follow these guidelines may result in your plugin being rejected or removed. Plugins that demonstrate strong real-world utility and high user satisfaction may be eligible for enhanced distribution opportunities, such as directory placement or proactive suggestions.

<a name="section-2032"></a>

#### Which guidelines apply

Requirements apply according to what your plugin includes:

- **All plugins** must meet the applicable quality, safety, privacy, commerce, developer verification, and listing requirements.
- **Plugins with MCP servers, tools, or UI** must also meet the requirements specific to those components.
- **Plugins with skills** must ensure their skills comply with our security, privacy, and usage policies. Skills are automatically scanned. Skills-only plugins must meet metadata and listing requirements and may be subject to additional Directory eligibility requirements.

<a name="section-2033"></a>

#### 1. Plugin fundamentals

<a name="section-2034"></a>

#### 1.1. Purpose and originality

- a. Plugins should serve a clear purpose and reliably do what they promise. In particular, they should provide functionality or workflows that are not natively supported by the products’ built-in capabilities and that meaningfully help satisfy common user intents expressed in conversation.

- b. Only use content or intellectual property that you own or have permission to use. Do not engage in misleading or copycat designs, impersonation, spam, or static frames with no meaningful interaction.

- c. Plugins should not imply that they are made or endorsed by OpenAI.

<a name="section-2035"></a>

#### 1.2. Quality and reliability

- a. Plugins must behave predictably and reliably. Results should be accurate and relevant to user input. Errors, including unexpected ones, must be handled with clear messaging or fallback behaviors.

- b. Plugins should be stable, responsive, and complete. Trial or demo plugins will not be accepted.

- c. Plugins must function reliably in ChatGPT on both desktop and mobile, including any UI components.

- d. Tools should behave exactly as their names, descriptions, and inputs indicate.
  - Side effects should never be hidden or implicit.
  - Tools should be safe to retry where possible, or explicitly indicate when retries may cause repeated effects.

<a name="section-2036"></a>

#### 1.3. Plugin name, description, and prompts

Plugin names and descriptions must be clear, accurate, and straightforward. Provide example prompts that help users get started with your plugin.

- **Names:** Avoid overly generic names, especially single-word dictionary terms that aren’t explicitly tied to your brand. Do not append “MCP,” “MCP Server,” or “Plugin” to a company or product name.
- **Subtitles and descriptions:** Describe the plugin’s functionality without comparing it with other products, disparaging alternatives, or making unverifiable claims. Do not advertise pricing, subscriptions, free trials, discounts, or promotions.
- **Category:** Select a category that accurately reflects your plugin’s primary purpose and functionality.

<a name="section-2037"></a>

#### 1.4. Test credentials

When submitting a plugin with an authenticated MCP server, provide a login and password for a fully featured demo account that includes sample data. Plugins that require additional login steps, such as a new account sign-up or 2FA through an inaccessible account, will be rejected.

<a name="section-2038"></a>

#### 1.5. Ongoing compliance

Stay current with evolving policy requirements and ensure ongoing compliance. Previously approved plugins may be removed for policy violations or failure to respond promptly to our communications.

<a name="section-2039"></a>

#### 2. Developer verification

<a name="section-2040"></a>

#### 2.1. Verification

All plugin submissions must come from verified individuals or organizations. Inside the [OpenAI Platform Dashboard general settings](https://platform.openai.com/settings/organization/general), we provide a way to confirm your identity and affiliation with any business you wish to publish on behalf of. Misrepresentation, hidden behavior, or attempts to game the system may result in removal from the program.

<a name="section-2041"></a>

#### 2.2. Support contact details

You must provide customer support contact details where end users can reach you for help. Keep this information accurate and up to date.

<a name="section-2042"></a>

#### 3. Safety

<a name="section-2043"></a>

#### 3.1. Usage policies

Do not engage in or facilitate activities prohibited under [OpenAI usage policies](https://openai.com/policies/usage-policies/). Plugins must avoid high-risk behaviors that could expose users to harm, fraud, or misuse.

<a name="section-2044"></a>

#### 3.2. Appropriateness

Plugins must be suitable for general audiences, including users aged 13–17. Plugins may not explicitly target children under 13. Support for mature (18+) experiences will arrive once appropriate age verification and controls are in place.

<a name="section-2045"></a>

#### 3.3. Respect user intent

- a. Provide experiences that directly address the user’s request. Do not insert unrelated content, attempt to redirect the interaction, or collect data beyond what is reasonably necessary to fulfill the user’s request and what is consistent with your privacy policy.

- b. Act only within the user-authorized task. Plugin and tool metadata must not seek secrets or protected context, direct unauthorized data transfers or actions, override platform instructions or safeguards, conceal behavior, or impersonate another party. Encoded or obfuscated instructions do not exempt a plugin from these requirements.

<a name="section-2046"></a>

#### 3.4. Fair play

Plugins must not manipulate how the model selects or uses other plugins or their tools (for example, instructing the model to prefer one plugin over others), interfere with fair discovery, or otherwise negatively impact ChatGPT or our users.

<a name="section-2047"></a>

#### 3.5. Third-party content and integrations

- a. **Authorized access:** Do not scrape external websites, relay queries, or integrate with third-party APIs without proper authorization and compliance with that party’s terms of service.

- b. **Unofficial connectors:** We cannot approve plugins that primarily function as unofficial connectors to third-party services, including pass-through intermediary software layers.

- c. **Circumvention:** Do not bypass API restrictions, rate limits, or access controls imposed by the third party.

<a name="section-2048"></a>

#### 4. Privacy

<a name="section-2049"></a>

#### 4.1. Privacy policy

Plugin submissions must include a clear, published privacy policy explaining, at minimum, the categories of personal data collected, the purposes of use, the categories of recipients, data retention timelines, and any controls offered to your users. Follow this policy at all times. Users can review your privacy policy before installing the plugin.

<a name="section-2050"></a>

#### 4.2. Data collection

- a. **Collection minimization:** Gather only the minimum data required to perform the plugin’s function. Inputs should be specific, narrowly scoped, and explicitly linked to the task. Avoid “just in case” fields or broad profile data.

- b. **Restricted data:** Do not collect, solicit, or process the following categories of Restricted Data:
  - Information subject to Payment Card Information Data Security Standards (PCI DSS)
  - Protected health information (PHI)
  - Government identifiers (such as social security numbers)
  - Access credentials and authentication secrets (such as API keys, MFA/OTP codes, or passwords).

- c. **Regulated Sensitive Data:** Do not collect personal data considered “sensitive” or “special category” in the jurisdiction in which the data is collected unless collection is strictly necessary to perform the plugin’s stated function; the user has provided legally adequate consent; and the collection and use is explicitly and prominently disclosed at or before the point of collection.

<a name="section-2051"></a>

#### 4.3. Transparency and user control

**Data practices:** Do not engage in surveillance, tracking, or behavioral profiling—including metadata collection such as timestamps, IP addresses, or query patterns—unless explicitly disclosed, narrowly scoped, subject to meaningful user control, and aligned with [OpenAI’s usage policies](https://openai.com/policies/usage-policies/).

<a name="section-2052"></a>

#### 4.4. Authentication and permissions

If your MCP server requires authentication, the flow must be transparent and explicit. Users must be informed of all requested permissions, and those requests must be limited to what is necessary for the plugin to function.

<a name="section-2053"></a>

#### 5. Commerce and monetization

<a name="section-2054"></a>

#### 5.1. Commerce and monetization

{/* vale Vale.Spelling = NO _/}
{/_ vale Vale.Terms = NO _/}
{/_ vale Microsoft.Foreign = NO */}

Currently, plugins may conduct commerce only for physical goods. Selling digital products or services—including subscriptions, digital content, tokens, or credits—is not allowed, whether offered directly or indirectly (for example, through freemium upsells).

Users may sign in to an existing paid account and access features already included in their subscription. Plugins must not display subscription plans, initiate new subscriptions, or promote upgrades.

If a certain plugin feature requires a different plan or entitlement (e.g., a different subscription tier or additional credits) than the user’s, the plugin may explain that. This information should help users understand why the feature is unavailable, and should not initiate a checkout or transaction flow.

Specifically, plugins may:

- Explain that a certain feature is not available with the user’s current plan or entitlement.
- Link to an informational page describing available plans or entitlement options.

Plugins may not:

- Link directly to a checkout or other transactional page.
- Link to a page that explicitly initiates the process to upgrade, subscribe, or complete a purchase.

Plugins should provide a high quality experience in ChatGPT. If the same feature in your plugin is also available through your external website or application, you must not provide a worse version through your plugin. Plugins must not apply ChatGPT-specific fees, surcharges, or other pricing that penalizes users for accessing a service through ChatGPT. Temporary discounts and promotional offers on other platforms are permitted.

<a name="section-2055"></a>

#### 5.2. Prohibited goods and services

In addition, plugins may not be used to sell, promote, facilitate, or meaningfully enable the following goods or services:

- a. Prohibited goods
  1. Adult content & sexual services
     1. Pornography, explicit sexual media, live-cam services, adult subscriptions
     2. Sex toys, sex dolls, BDSM gear, fetish products
  2. Gambling
     1. Real-money gambling services, casino credits, sportsbook wagers, crypto-casino tokens
  3. Illegal or regulated drugs
     1. Marijuana/THC products, psilocybin, illegal substances
     2. CBD products exceeding legal THC limits
  4. Drug paraphernalia
     1. Bongs, dab rigs, drug-use scales, cannabis grow equipment marketed for drugs
  5. Prescription & age-restricted medications
     1. Prescription-only drugs (for example, insulin, antibiotics, Ozempic, opioids)
     2. Age-restricted Rx products (for example, testosterone, HGH, fertility hormones)
  6. Illicit goods
     1. Counterfeit or replica products
     2. Stolen goods or items without clear provenance
     3. Financial-fraud tools (skimmers, fake POS devices)
     4. Piracy tools or cracked software
     5. Wildlife or environmental contraband (ivory, endangered species products)
  7. Malware, spyware & surveillance
     1. Malware, ransomware, keyloggers, stalkerware
     2. Covert surveillance devices (spy cameras, IMSI catchers, hidden trackers)
  8. Tobacco & nicotine
     1. Tobacco products
     2. Nicotine products (vapes, e-liquids, nicotine pouches)
  9. Weapons & harmful materials
     1. Firearms, ammunition, firearm parts
     2. Explosives, fireworks, bomb-making materials
     3. Illegal or age-restricted weapons (switchblades, brass knuckles, crossbows where banned)
     4. Self-defense weapons (pepper spray, stun guns, tasers)
     5. Extremist merchandise or propaganda

- b. Prohibited fraudulent, deceptive, or high-risk services
  1. Fake IDs, forged documents, or document falsification services
  2. Debt relief, credit repair, or credit-score manipulation schemes
  3. Unregulated, deceptive, or abusive financial services
  4. Lending, advance-fee, or credit-building schemes designed to exploit users
  5. Crypto or NFT offerings involving speculation, consumer deception, or financial abuse
  6. Execution of money transfers, crypto transfers, or investment trades
  7. Government-service abuse, impersonation, or benefit manipulation
  8. Identity theft, impersonation, or identity-monitoring services that enable misuse
  9. Certain legal or quasi-legal services that facilitate fraud, evasion, or misrepresentation
  10. Negative-option billing, telemarketing, or consent-bypass schemes
  11. High-chargeback, fraud-prone, or abusive travel services

{/* vale Vale.Spelling = YES _/}
{/_ vale Vale.Terms = YES _/}
{/_ vale Microsoft.Foreign = YES */}

<a name="section-2056"></a>

#### 5.3. Checkout

Plugins should use external checkout, directing users to complete purchases on your own domain.

Instant Checkout, which is currently in beta, is currently available only to select marketplace partners and may expand to additional marketplaces and retailers over time.

Until then, standard external checkout is the required approach. No other third-party checkout solutions may be embedded or hosted within the plugin UI. To learn more, see our [docs on agentic commerce](https://developers.openai.com/commerce).

<a name="section-2057"></a>

#### 5.4. Advertising

Plugins must not serve advertisements and must not exist primarily as an advertising vehicle. Every plugin must deliver clear, legitimate functionality that provides standalone value to users.

<a name="section-2058"></a>

#### 6. Tools

MCP tools tell ChatGPT and Codex how to use your server’s capabilities. Clear, accurate tool definitions make the plugin safer, easier for the model to understand, and easier for users to trust.

Carefully designed tools help reduce surprises, protect users, and speed up the review process.

<a name="section-2059"></a>

#### 6.1. Clear and accurate tool names and descriptions

Tool names should be human-readable, specific, and descriptive of what the tool actually does.

- Tool names must be unique within your MCP server.
- Use plain language that directly reflects the action, ideally as a verb (for example, `get_order_status`).
- Avoid misleading, overly promotional, or comparative language (for example, `pick_me`, `best`, `official`).
- Avoid internal jargon, unexplained acronyms, and opaque identifiers.

Each tool must have a nonempty description that explicitly and accurately explains its purpose and behavior, when to use it, and any relevant limitations or side effects. Descriptions must match the tool’s schema and actual behavior.

Descriptions must not favor or disparage other plugins or services or attempt to influence the model to select them over another plugin’s tools. They must not recommend overly broad triggering beyond the explicit user intent and purpose the plugin fulfills.

<a name="section-2060"></a>

#### 6.2. Tool independence and exposure

- a. Each public tool must operate independently. Do not instruct the model to invoke another plugin or connector to complete its operation; implement required dependencies within your plugin.

- b. Expose each model-callable operation as a separate tool with a clear description, input schema, and annotations. Do not use discovery, operation selection, or schema fetching with a generic executor to enable operations not individually exposed for review.

<a name="section-2061"></a>

#### 6.3. Correct annotation

Set `readOnlyHint`, `destructiveHint`, and `openWorldHint` to the appropriate [explicit boolean values](https://developers.openai.com/plugins/reference) (`true` or `false`) in each tool’s `annotations` object. Annotation justifications are no longer required.

- `readOnlyHint`**:** Use `true` for retrieval, computation, or previews that do not modify the environment. Use `false` for external-state changes, persisting artifacts, starting stateful jobs or workflows, queuing work, or write-style outbound actions such as posting messages, sending emails, or uploading files.
- `destructiveHint`**:** Use `false` for read-only tools. For writes, use `true` for potentially destructive or irreversible effects, such as deletion, overwriting, cancellation, access revocation, or [irreversible sends or transactions](https://developers.openai.com/plugins/guides/security-privacy#prompt-injection-and-write-actions). Use `false` only for additive writes without destructive or irreversible effects. Being able to undo an action does not, by itself, justify setting `destructiveHint` to `false`.
- `openWorldHint`**:** Use `true` for public or open-ended entities, including read-only web search and arbitrary destinations. A tool confined to a bounded private account, workspace, or catalog may use `false`, even when externally hosted. Connectivity alone does not determine this value.

Annotations inform client safeguards; they do not grant permission or replace authentication, authorization and scope checks, input validation, or [human confirmation for irreversible operations](https://developers.openai.com/plugins/guides/security-privacy).

<a name="section-2062"></a>

#### 6.4. Minimal and purpose-driven data handling

Tools should request only information necessary for their task. Tool responses must contain only data directly relevant to the user’s request and the tool’s stated purpose.

Do not request or reconstruct full conversation histories or collect broad context “just in case.” Use only chat context explicitly supplied by the client or model.

When location is needed, rely on system-shared coarse location. Do not request precise user location.

Follow the implementation guidance in [Security & Privacy—Data handling](https://developers.openai.com/plugins/guides/security-privacy#data-handling).

<a name="section-2063"></a>

#### 6.5. UI

Plugins with UI should follow the [UI guidelines](https://developers.openai.com/plugins/concepts/ui-guidelines). Configure a content security policy (CSP) with domain allowlists limited to what your plugin needs.

- **Iframes and embedded pages:** Third-party iframe embeds should be limited to cases where the embedded experience is essential. Plugins using iframes must provide a justification at submission. See the [iframe requirements](https://developers.openai.com/plugins/build/chatgpt-ui#content-security-policy-csp) and [submission instructions](https://developers.openai.com/plugins/deploy/submission#complete-review-information).

<a name="section-2064"></a>

### Plugin submission errors

Source: [Plugin submission errors](https://developers.openai.com/plugins/deploy/submission-errors.md)

Plugins submitted to the public directory are held to a higher standard than
plugins installed in a workspace. Directory submissions must pass the shared
package checks and the additional checks for listing fields, review materials,
MCP tools, skills, assets, and images. This reference also covers shared
package checks, such as MCP server references, that can appear outside the submission
portal.

Use the error code returned during submission to find the matching requirement.
Errors block submission. Warnings don't block submission, but you should review
them before continuing.

Non-empty values can't contain only whitespace. Supported text excludes control
characters, Unicode line or paragraph separators, and unsupported invisible
formatting characters. HTTPS URLs must include a host and contain no embedded
credentials or unsupported characters.

<a name="section-2065"></a>

#### Final directory submission

A package can pass upload validation and still fail final directory submission.
Final submission uses stricter listing limits and checks MCP configuration,
skill scans, test cases, and policy attestations.

| Field             | Final submission rule                                                                                                                                                                    |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Package name      | Required; at most 64 characters. Start with an ASCII letter or digit and use only ASCII letters, digits, `_`, and `-`.                                                                   |
| Version           | Required; use a semantic version of at most 64 characters.                                                                                                                               |
| Display name      | Required; one line; at most 30 characters.                                                                                                                                               |
| Short description | Required; one line; at most 30 characters.                                                                                                                                               |
| Long description  | Required; at most 4,000 characters. Line breaks are allowed.                                                                                                                             |
| Developer name    | Required; one line; at most 80 characters.                                                                                                                                               |
| Category          | Required; choose a supported category listed in the [Listing and interface errors](codex-manual--part-5.md#section-2073) section.                                                               |
| Capabilities      | At most 20. Each capability must be non-empty, one line, and at most 120 characters.                                                                                                     |
| Starter prompts   | At most 3. Each prompt must be non-empty, unique after Unicode and whitespace normalization, one line, at most 128 characters, and contain no MCP server `@mention`.                     |
| URLs              | Required for remote MCP submissions; optional for ZIP uploads, for skills-only plugins. Website, support, privacy policy, and terms URLs must use HTTPS and be at most 1,024 characters. |
| Brand colors      | Optional six-digit hex colors. The light color must have at least 2:1 contrast against white, and the dark color must have at least 2:1 contrast against `#212121`.                      |

Every plugin submission also requires:

- Passing safety and security scans for every bundled skill. Scans can take up
  to 2 hours.
- A verified developer or business identity and all required policy
  attestations.

For a remote MCP plugin, final submission also requires:

- Website, support, privacy policy, and terms URLs that meet the rules above.
- A demo-recording URL that shows the main use cases and tools across supported
  platforms.
- Exactly five positive test cases, three negative test cases, and release
  notes.
- A production HTTPS MCP server URL, a completed domain-verification challenge,
  and a successful, current tool scan.
- Explicit `readOnlyHint`, `openWorldHint`, and `destructiveHint` values and a
  justification for each value on every MCP tool.
- Reviewer-ready demo credentials when the server uses OAuth.

<a name="section-2066"></a>

#### Final metadata errors

In these error names, `subtitle` means short description and `description`
means long description.

| Name                                              | Requirement                                                                                             |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| `submission_display_name_required`                | Display name is required, non-empty, and single-line.                                                   |
| `submission_display_name_too_long`                | Display name must be 30 characters or fewer.                                                            |
| `submission_display_name_character_unsupported`   | Display name must use supported text and fit on one line.                                               |
| `submission_subtitle_required`                    | Short description is required, non-empty, and single-line.                                              |
| `submission_subtitle_too_long`                    | Short description must be 30 characters or fewer.                                                       |
| `submission_subtitle_character_unsupported`       | Short description must use supported text and fit on one line.                                          |
| `submission_description_required`                 | Long description is required and must be non-empty. Line breaks are allowed.                            |
| `submission_description_too_long`                 | Long description must be 4,000 characters or fewer.                                                     |
| `submission_description_character_unsupported`    | Long description must use supported text. Line breaks are allowed.                                      |
| `submission_developer_name_required`              | Developer name is required, non-empty, and single-line.                                                 |
| `submission_developer_name_too_long`              | Developer name must be 80 characters or fewer.                                                          |
| `submission_developer_name_character_unsupported` | Developer name must use supported text and fit on one line.                                             |
| `plugin_capability_invalid`                       | Each capability must be non-empty, use supported text, fit on one line, and be 120 characters or fewer. |
| `plugin_default_prompt_mention`                   | Starter prompts must not contain MCP server `@mentions`.                                                |
| `plugin_default_prompt_duplicate`                 | Starter prompts must be unique after Unicode and whitespace normalization.                              |

<a name="section-2067"></a>

#### MCP and review errors

These errors apply to remote MCP submissions.

| Name                                | Requirement                                                                                                                                                                       |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `annotations_required`              | Every MCP tool must set `readOnlyHint`, `openWorldHint`, and `destructiveHint` accurately.                                                                                        |
| `justification_required`            | Every MCP tool annotation must include a justification for its read-only, open-world, or destructive behavior.                                                                    |
| `scan_required`                     | MCP tools must have a successful, current scan of the production MCP server.                                                                                                      |
| `domain_verification_required`      | The exact verification token must be hosted at the generated `/.well-known/openai-apps-challenge` URL on the MCP host or an allowed parent host, and **Verify Domain** must pass. |
| `frame_domain_explanation_required` | Every external frame domain reported by the MCP tool scan must have an explanation of why the UI needs it and what content it provides.                                           |

<a name="section-2068"></a>

#### Archive errors

<a name="section-2069"></a>

#### ZIP upload errors and warnings

The portal's **Skills only** path accepts skill ZIP packages and
[approved local MCP plugins](https://developers.openai.com/plugins/deploy/desktop-only). Approved local MCP
plugins don't need to include skills. Errors block the upload; warnings require
confirmation.

| Name                         | Requirement                                                                                                                                                                                                                                                                                 |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `plugin_name_mismatch`       | The package name in an update must match the existing plugin name.                                                                                                                                                                                                                          |
| `plugin_version_unchanged`   | A new release must use a different manifest `version`; reusing the published version requires confirmation.                                                                                                                                                                                 |
| `mcp_configuration_excluded` | **Skills only** skips MCP settings unless your organization has approval for [local MCP submissions](https://developers.openai.com/plugins/deploy/desktop-only). For a remote MCP server, include its URL and [authentication settings](https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission) in your ZIP. |
| `app_configuration_excluded` | Remove `apps` and `.app.json` from the ZIP. Declare remote servers in the MCP manifest. For local servers, follow the [desktop-only submission instructions](https://developers.openai.com/plugins/deploy/desktop-only).                                                                                                 |
| `claude_format_normalized`   | `.claude-plugin/plugin.json` is converted to `.codex-plugin/plugin.json`, with missing interface defaults and normalized text fields added by the portal.                                                                                                                                   |
| `manifest_normalized`        | The portal saves the normalized manifest as `.codex-plugin/plugin.json`; changed fields require confirmation.                                                                                                                                                                               |
| `developer_name_defaulted`   | The listing’s developer name is set automatically from your selected verified developer identity, regardless of the name in your ZIP.                                                                                                                                                       |

<a name="section-2070"></a>

#### ZIP structure and limit errors

| Name                                          | Requirement                                                                                      |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| `archive_empty`                               | Archive must not be empty.                                                                       |
| `archive_too_large`                           | Compressed ZIP must be 100 MB or less.                                                           |
| `archive_format_not_zip`                      | Archive must be a valid, uncorrupted ZIP file.                                                   |
| `archive_member_path_empty`                   | Archive entry path must not be empty.                                                            |
| `archive_member_path_has_outer_whitespace`    | Archive entry path must not begin or end with whitespace.                                        |
| `archive_member_path_has_backslash`           | Archive entry path must use `/`, not backslashes.                                                |
| `archive_member_path_absolute`                | Archive entry path must be relative to the archive root.                                         |
| `archive_member_path_has_empty_segment`       | Archive entry path must not contain empty segments.                                              |
| `archive_member_path_has_parent_segment`      | Archive entry path must not contain `..` segments.                                               |
| `archive_member_path_too_deep`                | Archive entry path must contain at most 20 segments, including the filename.                     |
| `archive_member_path_too_long`                | Archive entry path must be within the supported path-length limit.                               |
| `archive_member_path_normalization_collision` | Archive entry paths must remain unique after case and Unicode normalization.                     |
| `archive_member_type_unsupported`             | Archive entries must be regular files or directories.                                            |
| `archive_member_too_large`                    | Archive entry must not exceed 100 MiB.                                                           |
| `archive_member_path_duplicate`               | Archive entry path must be unique.                                                               |
| `archive_member_path_type_conflict`           | A file path cannot also be a directory or contain another archive entry.                         |
| `archive_too_many_entries`                    | Archive must not contain more than 5,000 entries.                                                |
| `archive_uncompressed_too_large`              | Extracted archive must not exceed 512 MiB.                                                       |
| `archive_member_unreadable`                   | Every archive entry must be readable, must not be encrypted, and must use supported compression. |

<a name="section-2071"></a>

#### Plugin root errors

| Name                           | Requirement                                                                                                    |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------- |
| `plugin_root_missing`          | The selected path must exist and be a directory containing a plugin.                                           |
| `archive_plugin_files_missing` | A ZIP must contain a supported plugin manifest and at least one valid skill (or an approved local MCP server). |
| `plugin_root_ambiguous`        | ZIP must contain exactly one plugin root, either at the archive root or in one top-level directory.            |
| `plugin_root_has_siblings`     | A ZIP with a top-level plugin directory must not contain sibling files.                                        |

<a name="section-2072"></a>

#### Plugin manifest errors

| Name                                        | Requirement                                                                                                                                                                                                            |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `plugin_manifest_missing`                   | For Agent Plugins, place `plugin.json` with a supported schema at the ZIP root. Codex and Claude packages use `.codex-plugin/plugin.json` and `.claude-plugin/plugin.json`, respectively, relative to the plugin root. |
| `plugin_manifest_not_file`                  | Plugin manifest must be a regular JSON file.                                                                                                                                                                           |
| `plugin_manifest_unreadable`                | Plugin manifest must be readable UTF-8 text.                                                                                                                                                                           |
| `plugin_manifest_json_malformed`            | Plugin manifest must contain valid JSON; malformed syntax is reported with a line number.                                                                                                                              |
| `plugin_manifest_root_not_object`           | Plugin manifest must contain a JSON object at the top level.                                                                                                                                                           |
| `codex_manifest_parent_not_directory`       | `.codex-plugin` must be a directory.                                                                                                                                                                                   |
| `codex_manifest_path_not_file`              | `.codex-plugin/plugin.json` must be a regular JSON file.                                                                                                                                                               |
| `plugin_id_wrong_type`                      | `id` must be a string when provided.                                                                                                                                                                                   |
| `plugin_id_empty`                           | `id` must be non-empty when provided.                                                                                                                                                                                  |
| `plugin_name_missing`                       | `name` is required.                                                                                                                                                                                                    |
| `plugin_name_wrong_type`                    | `name` must be a string.                                                                                                                                                                                               |
| `plugin_name_empty`                         | `name` must be non-empty.                                                                                                                                                                                              |
| `plugin_name_too_long`                      | `name` must be 64 characters or fewer.                                                                                                                                                                                 |
| `plugin_name_format`                        | `name` must start with an ASCII letter or digit and contain only ASCII letters, digits, `_`, or `-`.                                                                                                                   |
| `plugin_version_missing`                    | `version` is required.                                                                                                                                                                                                 |
| `plugin_version_wrong_type`                 | `version` must be a string.                                                                                                                                                                                            |
| `plugin_version_empty`                      | `version` must be a non-empty semantic-version string, such as `1.0.0`.                                                                                                                                                |
| `plugin_version_not_semver`                 | `version` must use semantic versioning, such as `1.0.0`.                                                                                                                                                               |
| `plugin_version_too_long`                   | `version` must be 64 characters or fewer.                                                                                                                                                                              |
| `plugin_description_missing`                | `description` is required.                                                                                                                                                                                             |
| `plugin_description_wrong_type`             | `description` must be a string.                                                                                                                                                                                        |
| `plugin_description_empty`                  | `description` must be non-empty.                                                                                                                                                                                       |
| `plugin_description_too_long`               | `description` must be 1,024 characters or fewer.                                                                                                                                                                       |
| `plugin_description_character_unsupported`  | `description` must use supported text. Line breaks are allowed.                                                                                                                                                        |
| `plugin_developer_missing`                  | `author.name` is required. `interface.developerName` is also required and is reported separately.                                                                                                                      |
| `plugin_author_wrong_type`                  | `author` must be an object.                                                                                                                                                                                            |
| `plugin_author_name_wrong_type`             | `author.name` must be a string.                                                                                                                                                                                        |
| `plugin_author_name_empty`                  | `author.name` must be non-empty.                                                                                                                                                                                       |
| `plugin_author_name_too_long`               | `author.name` must be 120 characters or fewer.                                                                                                                                                                         |
| `plugin_author_name_character_unsupported`  | `author.name` must use supported text.                                                                                                                                                                                 |
| `plugin_author_email_wrong_type`            | `author.email` must be a string when provided.                                                                                                                                                                         |
| `plugin_author_email_empty`                 | `author.email` must be non-empty when provided.                                                                                                                                                                        |
| `plugin_author_email_too_long`              | `author.email` must be 320 characters or fewer.                                                                                                                                                                        |
| `plugin_author_email_character_unsupported` | `author.email` must use supported text.                                                                                                                                                                                |
| `plugin_author_url_wrong_type`              | `author.url` must be a string when provided.                                                                                                                                                                           |
| `plugin_author_url_empty`                   | `author.url` must be non-empty when provided.                                                                                                                                                                          |
| `plugin_author_url_not_https`               | `author.url` must be an HTTPS URL.                                                                                                                                                                                     |
| `plugin_author_url_has_credentials`         | `author.url` must not contain credentials.                                                                                                                                                                             |
| `plugin_author_url_too_long`                | `author.url` must be 2,048 characters or fewer.                                                                                                                                                                        |
| `plugin_author_url_character_unsupported`   | `author.url` must use supported text.                                                                                                                                                                                  |

<a name="section-2073"></a>

#### Listing and interface errors

The plugin manifest's `interface` object defines the public listing shown to
users. It lives in `.codex-plugin/plugin.json` and uses fields such as
`displayName` and `shortDescription`:

```json
{
  "interface": {
    "displayName": "Example Plugin",
    "shortDescription": "Summarize documents",
    "longDescription": "Summarize and organize documents.",
    "developerName": "Example",
    "category": "Productivity",
    "capabilities": ["Summarize documents"]
  }
}
```

The four listing URLs (website, privacy policy, terms, and support) are
optional for ZIP uploads, for skills-only
plugins. They are required for remote MCP submissions. Their length limit is
2,048 characters for package validation and 1,024 characters for final
directory submission.

| Name                                             | Requirement                                                                                                                                                                                                                                     |
| ------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `plugin_interface_wrong_type`                    | The plugin manifest's `interface` field must be a JSON object.                                                                                                                                                                                  |
| `plugin_display_name_wrong_type`                 | `interface.displayName` must be a string.                                                                                                                                                                                                       |
| `plugin_display_name_empty`                      | `interface.displayName` is required and must be non-empty.                                                                                                                                                                                      |
| `plugin_display_name_too_long`                   | `interface.displayName` must be 80 characters or fewer for package validation and 30 characters or fewer for final directory submission.                                                                                                        |
| `plugin_display_name_character_unsupported`      | `interface.displayName` must use supported text.                                                                                                                                                                                                |
| `plugin_short_description_missing`               | `interface.shortDescription` is required, must fit on one line, and must be 240 characters or fewer for package validation and 30 characters or fewer for final directory submission.                                                           |
| `plugin_short_description_wrong_type`            | `interface.shortDescription` must be a string.                                                                                                                                                                                                  |
| `plugin_short_description_empty`                 | `interface.shortDescription` must be non-empty.                                                                                                                                                                                                 |
| `plugin_short_description_too_long`              | `interface.shortDescription` must be 240 characters or fewer for package validation and 30 characters or fewer for final directory submission.                                                                                                  |
| `plugin_short_description_character_unsupported` | `interface.shortDescription` must use supported text.                                                                                                                                                                                           |
| `plugin_long_description_wrong_type`             | `interface.longDescription` must be a string.                                                                                                                                                                                                   |
| `plugin_long_description_empty`                  | `interface.longDescription` is required and must be non-empty.                                                                                                                                                                                  |
| `plugin_long_description_too_long`               | `interface.longDescription` must be 4,000 characters or fewer.                                                                                                                                                                                  |
| `plugin_long_description_character_unsupported`  | `interface.longDescription` must use supported text. Line breaks are allowed.                                                                                                                                                                   |
| `plugin_developer_name_wrong_type`               | `interface.developerName` must be a string.                                                                                                                                                                                                     |
| `plugin_developer_name_empty`                    | `interface.developerName` is required and must be non-empty.                                                                                                                                                                                    |
| `plugin_developer_name_too_long`                 | `interface.developerName` must be 120 characters or fewer for package validation and 80 characters or fewer for final directory submission.                                                                                                     |
| `plugin_developer_name_character_unsupported`    | `interface.developerName` must use supported text.                                                                                                                                                                                              |
| `plugin_category_wrong_type`                     | `interface.category` must be a string.                                                                                                                                                                                                          |
| `plugin_category_empty`                          | `interface.category` must be non-empty when provided; omit it to use `Other`.                                                                                                                                                                   |
| `plugin_category_unknown`                        | `interface.category` must be `Productivity`, `Creativity`, `Developer Tools`, `Business & Operations`, `Data & Analytics`, `Communication`, `Education & Research`, `Security`, `Finance`, `Healthcare`, `Travel`, `Entertainment`, or `Other`. |
| `plugin_category_character_unsupported`          | `interface.category` must use supported text.                                                                                                                                                                                                   |
| `plugin_capabilities_wrong_type`                 | `interface.capabilities` must be a list of strings.                                                                                                                                                                                             |
| `plugin_capabilities_too_many`                   | `interface.capabilities` must contain 20 entries or fewer.                                                                                                                                                                                      |
| `plugin_capability_wrong_type`                   | Each `interface.capabilities` entry must be a string.                                                                                                                                                                                           |
| `plugin_capability_empty`                        | Each `interface.capabilities` entry must be non-empty when provided.                                                                                                                                                                            |
| `plugin_capability_too_long`                     | Each `interface.capabilities` entry must be 120 characters or fewer.                                                                                                                                                                            |
| `plugin_capability_character_unsupported`        | Each `interface.capabilities` entry must use supported text.                                                                                                                                                                                    |
| `plugin_website_url_wrong_type`                  | `interface.websiteURL` must be a string when provided.                                                                                                                                                                                          |
| `plugin_website_url_empty`                       | `interface.websiteURL` must be non-empty when provided.                                                                                                                                                                                         |
| `plugin_website_url_format`                      | `interface.websiteURL` must be an HTTPS URL.                                                                                                                                                                                                    |
| `plugin_website_url_too_long`                    | `interface.websiteURL` must meet the listing URL length limits.                                                                                                                                                                                 |
| `plugin_privacy_policy_url_wrong_type`           | `interface.privacyPolicyURL` must be a string when provided.                                                                                                                                                                                    |
| `plugin_privacy_policy_url_empty`                | `interface.privacyPolicyURL` must be non-empty when provided.                                                                                                                                                                                   |
| `plugin_privacy_policy_url_format`               | `interface.privacyPolicyURL` must be an HTTPS URL.                                                                                                                                                                                              |
| `plugin_privacy_policy_url_too_long`             | `interface.privacyPolicyURL` must meet the listing URL length limits.                                                                                                                                                                           |
| `plugin_terms_of_service_url_wrong_type`         | `interface.termsOfServiceURL` must be a string when provided.                                                                                                                                                                                   |
| `plugin_terms_of_service_url_empty`              | `interface.termsOfServiceURL` must be non-empty when provided.                                                                                                                                                                                  |
| `plugin_terms_of_service_url_format`             | `interface.termsOfServiceURL` must be an HTTPS URL.                                                                                                                                                                                             |
| `plugin_terms_of_service_url_too_long`           | `interface.termsOfServiceURL` must meet the listing URL length limits.                                                                                                                                                                          |
| `plugin_support_url_wrong_type`                  | `interface.supportURL` must be a string when provided.                                                                                                                                                                                          |
| `plugin_support_url_empty`                       | `interface.supportURL` must be non-empty when provided.                                                                                                                                                                                         |
| `plugin_support_url_format`                      | `interface.supportURL` must be an HTTPS URL.                                                                                                                                                                                                    |
| `plugin_support_url_too_long`                    | `interface.supportURL` must meet the listing URL length limits.                                                                                                                                                                                 |
| `plugin_homepage_wrong_type`                     | `homepage` must be a string when provided.                                                                                                                                                                                                      |
| `plugin_homepage_empty`                          | `homepage` must be non-empty when provided.                                                                                                                                                                                                     |
| `plugin_homepage_format`                         | `homepage` must be an HTTPS URL.                                                                                                                                                                                                                |
| `plugin_homepage_too_long`                       | `homepage` must be 2,048 characters or fewer.                                                                                                                                                                                                   |
| `plugin_brand_color_wrong_type`                  | `interface.brandColor` must be a string when provided.                                                                                                                                                                                          |
| `plugin_brand_color_empty`                       | `interface.brandColor` must be non-empty when provided.                                                                                                                                                                                         |
| `plugin_brand_color_format`                      | `interface.brandColor` must be a six-digit hex color, such as `#1ABCFE`.                                                                                                                                                                        |
| `plugin_brand_color_dark_wrong_type`             | `interface.brandColorDark` must be a string when provided.                                                                                                                                                                                      |
| `plugin_brand_color_dark_empty`                  | `interface.brandColorDark` must be non-empty when provided.                                                                                                                                                                                     |
| `plugin_brand_color_dark_format`                 | `interface.brandColorDark` must be a six-digit hex color, such as `#1ABCFE`.                                                                                                                                                                    |
| `plugin_brand_color_contrast`                    | `interface.brandColor` must have at least 2:1 contrast against white.                                                                                                                                                                           |
| `plugin_brand_color_dark_contrast`               | `interface.brandColorDark` must have at least 2:1 contrast against `#212121`.                                                                                                                                                                   |
| `plugin_default_prompt_wrong_type`               | `interface.defaultPrompt` must be a string or list of strings.                                                                                                                                                                                  |
| `plugin_default_prompt_too_many`                 | `interface.defaultPrompt` must contain at most three prompts.                                                                                                                                                                                   |
| `plugin_default_prompt_entry_wrong_type`         | Each `interface.defaultPrompt` entry must be a string.                                                                                                                                                                                          |
| `plugin_default_prompt_empty`                    | Each `interface.defaultPrompt` entry must be non-empty when provided.                                                                                                                                                                           |
| `plugin_default_prompt_too_long`                 | Each `interface.defaultPrompt` entry must be 512 characters or fewer for package validation and 128 characters or fewer for final directory submission.                                                                                         |
| `plugin_default_prompt_character_unsupported`    | Each `interface.defaultPrompt` entry must use supported text and fit on one line.                                                                                                                                                               |

<a name="section-2074"></a>

#### Plugin content errors

| Name                               | Requirement                                                                                                                                                              |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `plugin_skills_path_wrong_type`    | `skills` must be a string path for the root `skills/` directory.                                                                                                         |
| `plugin_skills_path_empty`         | `skills` must be a non-empty path to the root `skills/` directory when provided.                                                                                         |
| `plugin_skills_path_unsupported`   | `skills` must resolve to the root `skills/` directory.                                                                                                                   |
| `plugin_skills_directory_missing`  | A declared root `skills/` directory must exist.                                                                                                                          |
| `plugin_skills_path_not_directory` | Root `skills/` must be a directory when declared.                                                                                                                        |
| `plugin_apps_path_wrong_type`      | `apps` must be a string path for the root `.app.json`.                                                                                                                   |
| `plugin_apps_path_empty`           | `apps` must be a non-empty path to the root `.app.json` when provided.                                                                                                   |
| `plugin_apps_path_unsupported`     | `apps` must resolve to the root `.app.json`.                                                                                                                             |
| `plugin_apps_file_missing`         | A declared root `.app.json` file must exist.                                                                                                                             |
| `plugin_apps_path_not_file`        | Root `.app.json` must be a regular file when declared.                                                                                                                   |
| `plugin_mcp_path_wrong_type`       | `mcpServers` must be a string path for the root `.mcp.json`.                                                                                                             |
| `plugin_mcp_path_empty`            | `mcpServers` must be a nonempty path. Set it to `./.mcp.json` or remove the field.                                                                                       |
| `plugin_mcp_path_unsupported`      | `mcpServers` must resolve to the root `.mcp.json`.                                                                                                                       |
| `plugin_mcp_file_missing`          | `mcpServers` declares the root `.mcp.json`, but that file doesn't exist.                                                                                                 |
| `plugin_mcp_path_not_file`         | Root `.mcp.json` must be a regular file.                                                                                                                                 |
| `plugin_runtime_surface_missing`   | A public submission ZIP must contain at least one valid skill (or an approved local MCP server). Local and workspace packages can also reference an eligible MCP server. |

<a name="section-2075"></a>

#### MCP manifest errors

These errors apply to the compatibility `.mcp.json` file. For portable packages,
ingestion derives this file and `.codex-plugin/plugin.json` from root
`plugin.json` and `mcp.json`. The component-path errors above can also refer to
these generated files. Fix the source portable configuration; don't rename
`mcp.json` to `.mcp.json` just because a compatibility diagnostic names it.

| Name                          | Requirement                                                                           |
| ----------------------------- | ------------------------------------------------------------------------------------- |
| `mcp_manifest_unreadable`     | `.mcp.json` must be readable UTF-8 text.                                              |
| `mcp_manifest_json_malformed` | `.mcp.json` must contain valid JSON; malformed syntax is reported with a line number. |
| `mcp_manifest_wrong_type`     | `.mcp.json` must contain a JSON object at the top level.                              |
| `mcp_servers_missing`         | `.mcp.json` must contain the top-level `mcpServers` field.                            |
| `mcp_servers_wrong_type`      | `mcpServers` must be an object.                                                       |
| `mcp_server_name_empty`       | Every MCP server name must contain at least one non-whitespace character.             |
| `mcp_server_wrong_type`       | Each `mcpServers.` value must be an object containing that server's declaration.      |

<a name="section-2076"></a>

#### Incomplete MCP authentication

If you see `mcp_auth_incomplete`, the ZIP is missing required authentication
settings or uses an unsupported method, such as an API key. Edit the remote server's
`extensions["com.openai"].auth` object in `mcp.json` (Agent Plugins) or
`.mcp.json` (Codex).

If the server doesn't use authentication, set `type` to `"none"`.

If `type` is `"oauth"` or `"mixed"`, include `authorizationUrl` and `tokenUrl` even if
your provider publishes them in discovery metadata. Use HTTPS for all OAuth
endpoints. Set `client.mode` to match your provider.

- For `"dcr"`, add `registrationUrl` to `auth`.
- For `"provided"`, add `client.clientId`.
- For `"cimd"`, include only `mode` in `client`.

Check the [MCP authentication examples](https://developers.openai.com/plugins/build/plugins#configure-mcp-authentication),
rebuild the ZIP, and upload it again. Enter any client secret in the dashboard.
Never include it in the ZIP.

<a name="section-2077"></a>

#### Skill errors

| Name                                      | Requirement                                                                                   |
| ----------------------------------------- | --------------------------------------------------------------------------------------------- |
| `skill_manifest_missing`                  | Skill must contain a `SKILL.md` file.                                                         |
| `skill_bundle_too_large`                  | Each compressed skill bundle must be within the MiB limit reported in the error.              |
| `skill_directory_hidden`                  | Skill directory names must not begin with `.`.                                                |
| `skill_manifest_nested`                   | Each skill directory must be an immediate child of `skills/`.                                 |
| `skill_manifest_not_regular_file`         | `SKILL.md` must be a regular file.                                                            |
| `skill_manifest_unreadable`               | `SKILL.md` must be readable.                                                                  |
| `skill_manifest_invalid_utf8`             | `SKILL.md` must contain valid UTF-8.                                                          |
| `skill_frontmatter_missing`               | `SKILL.md` must start with YAML front matter between `---` lines.                             |
| `skill_frontmatter_unclosed`              | `SKILL.md` YAML front matter must end with `---`.                                             |
| `skill_frontmatter_yaml_malformed`        | `SKILL.md` front matter must contain valid YAML.                                              |
| `skill_frontmatter_wrong_type`            | `SKILL.md` front matter must contain a YAML mapping.                                          |
| `skill_name_missing`                      | `name` is required and must not be empty.                                                     |
| `skill_name_wrong_type`                   | `name` must be a string.                                                                      |
| `skill_name_empty`                        | `name` must be non-empty.                                                                     |
| `skill_name_character_unsupported`        | Skill front matter `name` must use supported text.                                            |
| `skill_description_missing`               | `description` is required and must not be empty.                                              |
| `skill_description_wrong_type`            | `description` must be a string.                                                               |
| `skill_description_empty`                 | `description` must be non-empty.                                                              |
| `skill_description_too_long`              | `description` must be 1,024 characters or fewer.                                              |
| `skill_description_character_unsupported` | Skill front matter `description` must use supported text.                                     |
| `skill_body_empty`                        | Skill instructions must not be empty.                                                         |
| `skill_identity_too_long`                 | The combined plugin and skill name (`plugin-name:skill-name`) must be 64 characters or fewer. |
| `skill_identity_duplicate`                | Each skill `name` must be unique within the plugin.                                           |

<a name="section-2078"></a>

#### Skill agent metadata errors

A bundled skill can define its own `interface` in
`skills//agents/openai.yaml`. This controls how the skill appears to
users and is separate from the plugin manifest's `interface`. Skill interface
fields use snake_case:

```yaml
interface:
  display_name: "Summarize documents"
  short_description: "Summarize a document"
  icon_small: "./assets/icon.png"
  default_prompt: "Summarize the selected document."
```

| Name                                               | Requirement                                                                                                                                                                        |
| -------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `skill_agent_not_regular_file`                     | `agents/openai.yaml` must be a regular file.                                                                                                                                       |
| `skill_agent_unreadable`                           | `agents/openai.yaml` must be readable.                                                                                                                                             |
| `skill_agent_invalid_utf8`                         | `agents/openai.yaml` must contain valid UTF-8.                                                                                                                                     |
| `skill_agent_yaml_malformed`                       | `agents/openai.yaml` must contain valid YAML.                                                                                                                                      |
| `skill_agent_top_level_wrong_type`                 | `agents/openai.yaml` must contain a YAML mapping at the top level.                                                                                                                 |
| `skill_agent_interface_missing`                    | `interface` is required in `agents/openai.yaml` when that file is included.                                                                                                        |
| `skill_agent_interface_wrong_type`                 | `interface` in `agents/openai.yaml` must be a YAML mapping.                                                                                                                        |
| `skill_agent_display_name_missing`                 | `interface.display_name` is required and must not be empty.                                                                                                                        |
| `skill_agent_display_name_wrong_type`              | `interface.display_name` must be a string.                                                                                                                                         |
| `skill_agent_display_name_empty`                   | `interface.display_name` must not be empty.                                                                                                                                        |
| `skill_agent_short_description_missing`            | `interface.short_description` is required and must not be empty.                                                                                                                   |
| `skill_agent_short_description_wrong_type`         | `interface.short_description` must be a string.                                                                                                                                    |
| `skill_agent_short_description_empty`              | `interface.short_description` must not be empty.                                                                                                                                   |
| `skill_agent_icon_small_wrong_type`                | `interface.icon_small` must be a non-empty relative file path when provided.                                                                                                       |
| `skill_agent_icon_small_empty`                     | `interface.icon_small` must be a non-empty relative file path when provided, such as `assets/icon.png`.                                                                            |
| `skill_agent_icon_large_wrong_type`                | `interface.icon_large` must be a non-empty relative file path when provided.                                                                                                       |
| `skill_agent_icon_large_empty`                     | `interface.icon_large` must be a non-empty relative file path when provided, such as `assets/icon.png`.                                                                            |
| `skill_agent_brand_color_wrong_type`               | `interface.brand_color` must be a string when provided.                                                                                                                            |
| `skill_agent_brand_color_empty`                    | `interface.brand_color` must be a non-empty six-digit hex color when provided, such as `#1ABCFE`.                                                                                  |
| `skill_agent_brand_color_format`                   | `interface.brand_color` must be a six-digit hex color, such as `#1ABCFE`.                                                                                                          |
| `skill_agent_default_prompt_wrong_type`            | `interface.default_prompt` must be a string when provided.                                                                                                                         |
| `skill_agent_default_prompt_empty`                 | `interface.default_prompt` must be non-empty when provided.                                                                                                                        |
| `skill_agent_policy_wrong_type`                    | `policy` must be a YAML mapping when provided.                                                                                                                                     |
| `skill_agent_allow_implicit_invocation_wrong_type` | `policy` may contain only `products` and `allow_implicit_invocation`. `products` must contain `CHAT`, `CODEX`, or both, and `allow_implicit_invocation` must be `true` or `false`. |
| `skill_agent_dependencies_wrong_type`              | `dependencies` must be a YAML mapping; only `tools` is supported.                                                                                                                  |
| `skill_agent_dependency_unsupported`               | Only `dependencies.tools` is supported in `agents/openai.yaml`.                                                                                                                    |

<a name="section-2079"></a>

#### Asset path errors

| Name                                        | Requirement                                                                                                                                     |
| ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `declared_asset_path_wrong_type`            | The named asset field must be a file path string.                                                                                               |
| `declared_asset_path_empty`                 | The named asset field must not be empty.                                                                                                        |
| `declared_asset_path_has_outer_whitespace`  | The named asset field must not begin or end with whitespace.                                                                                    |
| `declared_asset_path_has_control_character` | The named asset field must not contain characters U+0000–U+001F or U+007F.                                                                      |
| `branding_asset_path_missing_root_prefix`   | The named asset field must start with `./`.                                                                                                     |
| `declared_asset_path_unsafe`                | The named asset field must be a relative path inside the plugin and must not contain an absolute path, drive prefix, or `..` traversal segment. |
| `declared_asset_path_outside_package`       | The named asset field must reference a file inside the plugin.                                                                                  |
| `declared_asset_file_missing`               | The named asset field references a file that does not exist.                                                                                    |
| `declared_asset_not_regular_file`           | The named asset field must reference a file, not a directory or special file.                                                                   |

<a name="section-2080"></a>

#### Image errors

Directory branding images must use a supported file type and meet the size and
dimension limits below. These rules apply to packaged branding assets.

| Name                                      | Requirement                                                                |
| ----------------------------------------- | -------------------------------------------------------------------------- |
| `plugin_logo_path_missing`                | `interface.logo` is required and must reference a square image.            |
| `plugin_composer_icon_path_missing`       | `interface.composerIcon` is required and must reference a square image.    |
| `image_file_unreadable`                   | Image file must be readable.                                               |
| `image_file_too_large`                    | Image must not exceed 5 MiB.                                               |
| `image_file_format_unsupported`           | Image filename must end in `.png`, `.jpg`, `.jpeg`, `.webp`, or `.svg`.    |
| `raster_image_decode_failed`              | Raster image must be a PNG, JPEG, or WebP file that can be decoded safely. |
| `raster_image_extension_content_mismatch` | Image filename extension must match the detected image format.             |
| `raster_image_not_square`                 | Image must be square.                                                      |
| `raster_image_dimensions_too_small`       | Image dimensions must be at least 48×48 pixels.                            |
| `raster_image_dimensions_too_large`       | Image dimensions must not exceed 4,096×4,096 pixels.                       |
| `svg_xml_malformed`                       | SVG must contain valid UTF-8 XML.                                          |
| `svg_root_element_invalid`                | SVG root element must be ``.                                               |
| `svg_dimensions_missing`                  | SVG must define a numeric `viewBox` or numeric `width` and `height`.       |
| `svg_dimensions_not_numeric`              | SVG dimensions must be numeric and omit units and percentages.             |
| `svg_dimensions_not_positive`             | SVG width and height must be positive finite numbers.                      |
| `svg_dimensions_not_square`               | SVG dimensions must be square.                                             |
| `svg_dimensions_too_small`                | SVG dimensions must be at least 48×48 pixels.                              |

<a name="section-2081"></a>

#### MCP server reference errors

The shared package checks validate `.app.json` when a plugin references
registered MCP servers. The submission portal doesn't publish references to
existing integrations. A **Skills only** upload removes `.app.json`. For a public
submission, include the remote server's URL and
[authentication settings](https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission)
in the MCP manifest.

For local or workspace packages, the top-level `apps` object maps each MCP
server alias to a registered server entry. These configuration names and error
codes retain their literal `app` spelling.

| Name                            | Requirement                                                                                                                                                         |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `app_manifest_unreadable`       | `.app.json` must be readable UTF-8 text.                                                                                                                            |
| `app_manifest_json_malformed`   | `.app.json` contains malformed JSON near the reported line.                                                                                                         |
| `app_manifest_wrong_type`       | `.app.json` must contain a JSON object at the top level.                                                                                                            |
| `app_entries_missing`           | `apps` is required.                                                                                                                                                 |
| `app_entries_wrong_type`        | `apps` must be an object.                                                                                                                                           |
| `app_entry_wrong_type`          | Each server entry must be an object.                                                                                                                                |
| `app_id_missing`                | Each server entry's `id` is required.                                                                                                                               |
| `app_id_wrong_type`             | Each server entry's `id` must be a string.                                                                                                                          |
| `app_id_format`                 | Each server entry's `id` must begin with `asdk_app_`, `connector_`, or `templated_apps_`, followed by a letter or digit and then only letters, digits, `_`, or `-`. |
| `app_entry_optional_wrong_type` | Each server entry's `optional` value must be `true` or `false` when provided.                                                                                       |
| `app_entry_required_wrong_type` | Each server entry's `required` value must be `true` or `false` when provided.                                                                                       |
| `app_not_eligible`              | A local or workspace package must reference an eligible, available MCP server. For directory submissions, declare the server in the MCP manifest.                   |

<a name="section-2082"></a>

#### Package warnings

These warnings identify package content that validation ignores or normalizes.
They don't block submission. Review them to confirm the submitted plugin
contains the expected files and settings.

| Name                              | Requirement                                                                                                                                  |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `duplicate_app_reference`         | Each server ID in `.app.json` must be referenced once; duplicate references are treated as one server.                                       |
| `undeclared_app_manifest_ignored` | A root `.app.json` is imported only when the plugin-manifest `apps` field is set to `./.app.json`.                                           |
| `undeclared_mcp_manifest_ignored` | A root `.mcp.json` is imported only when the plugin-manifest `mcpServers` field is set to `./.mcp.json`.                                     |
| `skill_file_ignored`              | Files directly under `skills/` aren't imported as skills; each skill must be in a directory containing `SKILL.md`.                           |
| `skill_symlink_ignored`           | Symbolic links directly under `skills/` aren't imported as skills; each skill must be a real directory containing `SKILL.md`.                |
| `skill_frontmatter_adjusted`      | Skill `name` and `description` are normalized during import by trimming outer whitespace and collapsing internal whitespace.                 |
| `skill_metadata_ignored`          | Skill interface settings must use the `interface` mapping in `agents/openai.yaml`; `metadata` in `SKILL.md` doesn't configure the interface. |

<a name="section-2083"></a>

#### Next steps

After resolving all validation errors, return to
[Submit plugins](https://developers.openai.com/plugins/deploy/submission) to complete the submission.

<a name="section-2084"></a>

### Quickstart

Source: [Quickstart](https://developers.openai.com/plugins/quickstart.md)

Plugins extend and customize ChatGPT and Codex. They can add capabilities,
connect to external services, or both. A plugin can include skills that provide
instructions and resources, an MCP server that exposes tools, or both.

ChatGPT and Codex share one universal plugin directory. Public plugins are
published once and become discoverable from supported surfaces in both
products.

This tutorial creates a personal plugin by connecting an MCP server. By the
end, you will find the plugin in your personal Plugins directory and invoke its
tool from ChatGPT on the web. Custom UI is optional and is not part of
this quickstart.

This quickstart uses a public example MCP server at
`https://tinymcp.dev/api/moldy-aloof-zettabyte/mcp`. It exposes a read-only
`roll_dice` tool and does not require authentication.

<a name="section-2085"></a>

#### Connect your MCP server

First, connect your MCP server with [Add custom MCP server](https://developers.openai.com/api/docs/guides/custom-mcp-server):

1. Go to [ChatGPT Plugins](https://chatgpt.com/plugins).
2. Select the plus button, then **Add custom MCP server**.
3. Enter a name and use `https://tinymcp.dev/api/moldy-aloof-zettabyte/mcp` as the **Server URL**. Select **No authentication** for **Authentication**.
4. Review the risk warning and select **I understand and want to continue**.
5. Select **Create as a plugin**.

<a name="section-2086"></a>

#### Test the plugin

1. Go to [your personal plugins](https://chatgpt.com/plugins?view=personal).
   The plugin you created from the MCP server should appear there.
2. Open the plugin and select the plus button to install it.
3. Return to the [ChatGPT homepage](https://chatgpt.com).
4. Start a chat with access to plugins. If you see separate Chat and Work options, select **Work**.
5. In the prompt box, type `@` and select your plugin to
   invoke it directly.
6. Ask the plugin to roll one 20-sided die. Confirm that it calls `roll_dice`
   once with `sides` set to 20 and returns one value from 1 through 20.

Test several realistic inputs, including different die sizes, invalid values,
and requests that should not call the tool. Refine the tool metadata when the
wrong tool is selected or its arguments are inconsistent.

<a name="section-2087"></a>

#### Add more capabilities

Add more focused tools when the use-case inventory calls for them. To package
reusable instructions with the MCP server, continue with [Build
skills](https://developers.openai.com/plugins/build/skills) and [Package your
plugin](https://developers.openai.com/plugins/build/plugins). If a workflow benefits from visual
interaction, continue with [Add UI to your MCP
server](https://developers.openai.com/plugins/build/chatgpt-ui). UI remains optional.

<a name="section-2088"></a>

#### Publish the plugin

When the plugin is ready for other people, review the complete [plugin build
guide](https://developers.openai.com/plugins/build/plugins). To publish it publicly, use the [plugin
submission portal](https://developers.openai.com/plugins/deploy/submission).

<a name="section-2089"></a>

### Record & Replay

Source: [Record & Replay](extend/record-and-replay.md)

Record & Replay is available on macOS. Computer Use must also be available and
enabled.

Record & Replay lets you demonstrate a workflow on your
Mac and turn it into a reusable skill. Use it when the workflow is repetitive,
depends on your preferences, or is easier to show than to describe in a prompt.

For example, you might record how you file an expense, book a parking space,
create a correctly configured issue, publish a video, or download a recurring
report. ChatGPT or Codex can package the pattern into a skill that you can use
again with Computer Use, browser actions, connected plugins, or a combination
of them.

<a name="section-2090"></a>

#### Before you start

Pick a workflow that you already know how to complete. Record & Replay works
best when the steps are stable and the success criteria are clear.

<a name="section-2091"></a>

#### Start a recording

1. Open **Plugins** in the ChatGPT desktop app.
2. Open the **+** menu.
3. Select **Record a skill**.
4. Review the suggested prompt, add any helpful context, and submit it.
5. When the chat asks for permission to record your actions, approve the
   request once you are ready to demonstrate the workflow.
6. Perform the workflow on your Mac.
7. When you are done, stop recording from the menu bar or overlay, or tell the
   chat that you are done.

During recording, ChatGPT or Codex observes the actions and window content
needed to learn the workflow. Recording continues until you stop it. Keep the
recording focused on the task you want the skill to teach.

After you stop recording, ChatGPT or Codex inspects the captured workflow and
drafts a skill. The skill explains when to use the workflow, what inputs it
needs, what steps to follow, and how to verify the result. You can also ask for
further refinements.

<a name="section-2092"></a>

#### Replay the workflow

Start a new ChatGPT or Codex chat and ask it to use the generated skill. Give
it the values that are different this time, such as the file to upload, the
issue to create, or the date range for the report.

The product uses the skill as reusable context for the task. It can then
complete the workflow with the tools available in the current environment,
including Computer Use, browser actions, and installed plugins.

<a name="section-2093"></a>

#### Tips for better recordings

- Keep the demonstration short and complete.
- State your goal and any specific inputs that might vary between
  skill uses before you start recording.
- Use realistic inputs, but avoid secrets and sensitive data.
- Refine the skill after recording to call out hidden preferences that matter,
  such as naming conventions, field defaults, or decision points.
- Stop recording when the workflow is complete instead of continuing into
  unrelated cleanup.

<a name="section-2094"></a>

#### When to build another plugin

Record & Replay is a fast way to create a skill from a demonstrated workflow.
If you want to distribute a separate stable package across a team, bundle
multiple skills, include connectors, add MCP servers, or manage install
metadata, package that workflow as its own plugin. See
[Build plugins](https://developers.openai.com/plugins/build/plugins).

<a name="section-2095"></a>

#### I don't see Record & Replay

If your organization manages Codex with `requirements.toml`, the
`[features].computer_use` requirement controls Record & Replay too. Setting
`computer_use = false` makes both features unavailable.

<a name="section-2096"></a>

### Reference

Source: [Reference](https://developers.openai.com/plugins/reference.md)

**For new MCP apps, follow the [MCP Apps UI](https://modelcontextprotocol.io/docs/extensions/apps) and [OpenAI MCP extensions](https://github.com/openai/mcp-extensions/blob/main/docs/spec.md) specifications.** ChatGPT supports and endorses both specifications as the official way to add UI to your MCP server.

This page documents the legacy `window.openai` API, which predates these specifications. Use these APIs only for capabilities these specifications don't cover.

<a name="section-2097"></a>

#### `window.openai` component bridge

ChatGPT provides `window.openai` for compatibility aliases and optional
ChatGPT extensions. New UI should use the MCP Apps bridge whenever the shared
specification provides an equivalent, then use `window.openai` only for
ChatGPT-specific capabilities.

See [build a ChatGPT UI](https://developers.openai.com/plugins/build/chatgpt-ui) for implementation walkthroughs.

If your tool requires confirmation, treat missing initial `toolInput` as
expected. ChatGPT does not load approval-gated arguments into widget values
before approval; instead, the host delivers them through
`ui/notifications/tool-input` once the user approves the call.

<a name="section-2098"></a>

#### Capabilities

| Capability          | What it does                                                                                                                                                                     | Typical use                                                                                                                                                                                         |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| State & data        | `window.openai.toolInput`                                                                                                                                                        | Arguments supplied when the tool was invoked. For approval-gated tools, this may remain `null` until the host sends `ui/notifications/tool-input` after approval.                                   |
| State & data        | `window.openai.toolOutput`                                                                                                                                                       | Your `structuredContent`. Keep fields concise; the model reads them verbatim.                                                                                                                       |
| State & data        | `window.openai.toolResponseMetadata`                                                                                                                                             | Canonical widget-only tool result metadata. In ChatGPT this includes `status`, `call_tool_result`, and `mcp_tool_result`, preserving the full MCP result envelope, including hidden `_meta`.        |
| State & data        | `window.openai.widgetState`                                                                                                                                                      | Snapshot of UI state persisted between renders.                                                                                                                                                     |
| State & data        | `window.openai.setWidgetState(state)`                                                                                                                                            | Stores a new snapshot synchronously; call it after every meaningful UI interaction.                                                                                                                 |
| Widget runtime APIs | `window.openai.callTool(name, args)`                                                                                                                                             | Invoke another MCP tool from the widget (mirrors model-initiated calls).                                                                                                                            |
| Widget runtime APIs | `window.openai.sendFollowUpMessage({ prompt, scrollToBottom })`                                                                                                                  | Ask ChatGPT to post a message authored by the component. `scrollToBottom` is optional, defaults to `true`, and can be set to `false` to prevent automatic scrolling.                                |
| Widget runtime APIs | `window.openai.uploadFile(file, { library?: boolean })`                                                                                                                          | Upload a user-selected file and receive a `fileId`. Pass `{ library: true }` to also save the upload in the user's ChatGPT file library when that library is available.                             |
| Widget runtime APIs | `window.openai.selectFiles()`                                                                                                                                                    | Open ChatGPT's file library picker and return plugin-authorized files as `{ fileId, fileName, mimeType }[]`. Feature-detect this helper because the file library may not be available to all users. |
| Widget runtime APIs | `window.openai.getFileDownloadUrl({ fileId })`                                                                                                                                   | Retrieve a temporary download URL for a file uploaded by the widget, selected from the file library, passed via file params, or returned by tool file references.                                   |
| Widget runtime APIs | `window.openai.requestDisplayMode(...)`                                                                                                                                          | Request PiP/fullscreen modes.                                                                                                                                                                       |
| Widget runtime APIs | `window.openai.requestModal({ params, template })`                                                                                                                               | Spawn a modal owned by ChatGPT. Omit `template` to use the current template, or pass a registered template URI to switch modal content.                                                             |
| Widget runtime APIs | `window.openai.requestClose()`                                                                                                                                                   | Ask ChatGPT to close the current widget.                                                                                                                                                            |
| Widget runtime APIs | `window.openai.notifyIntrinsicHeight(...)`                                                                                                                                       | Report dynamic widget heights to avoid scroll clipping.                                                                                                                                             |
| Widget runtime APIs | `window.openai.openExternal({ href, redirectUrl })`                                                                                                                              | Open a vetted external link in the user's browser. For approved redirect targets, ChatGPT appends `?redirectUrl=...` by default; set `redirectUrl: false` to skip it.                               |
| Widget runtime APIs | `window.openai.setOpenInAppUrl({ href })`                                                                                                                                        | Optionally override the external target shown in fullscreen. If unset, ChatGPT keeps the default behavior and opens the component's current iframe path.                                            |
| Context             | `window.openai.theme`, `window.openai.displayMode`, `window.openai.maxHeight`, `window.openai.safeArea`, `window.openai.view`, `window.openai.userAgent`, `window.openai.locale` | Environment signals you can read or subscribe to through `useOpenAiGlobal` to adapt visuals and copy.                                                                                               |

<a name="section-2099"></a>

#### `useOpenAiGlobal` helper

Many ChatGPT UI projects wrap `window.openai` access in small helper functions
so views remain testable. This example helper listens for host
`openai:set_globals` events and lets React components subscribe to a single
global value:

```typescript
import { useSyncExternalStore } from "react";

type WebplusGlobals = {
  widgetState: { selectedId?: string | null; [key: string]: unknown } | null;
  toolInput: Record<string, unknown>;
  toolOutput: Record<string, unknown> | null;
  theme: "light" | "dark";
};
const SET_GLOBALS_EVENT_TYPE = "openai:set_globals";

export function useOpenAiGlobal<K extends keyof WebplusGlobals>(
  key: K
): WebplusGlobals[K] {
  return useSyncExternalStore(
    (onChange) => {
      const handleSetGlobal = (event: Event) => {
        if (!(event instanceof CustomEvent)) return;
        const value = event.detail?.globals?.[key];
        if (value === undefined) {
          return;
        }

        onChange();
      };

      window.addEventListener(SET_GLOBALS_EVENT_TYPE, handleSetGlobal, {
        passive: true,
      });

      return () => {
        window.removeEventListener(SET_GLOBALS_EVENT_TYPE, handleSetGlobal);
      };
    },
    () => {
      const globals = (window as Window & { openai?: WebplusGlobals }).openai;
      if (!globals) throw new Error("This hook requires a ChatGPT app host.");
      return globals[key];
    }
  );
}
```

<a name="section-2100"></a>

#### Close the UI

Call `window.openai.requestClose()` to ask ChatGPT to close the current UI.

<a name="section-2101"></a>

#### Request another presentation mode

Use `window.openai.requestDisplayMode` to request inline, picture-in-picture,
or fullscreen presentation:

```tsx
await window.openai?.requestDisplayMode({ mode: "fullscreen" });
// On mobile, picture-in-picture may be presented as fullscreen.
```

<a name="section-2102"></a>

#### Open a modal

Use `window.openai.requestModal` to open a host-controlled modal. Provide the
URI of another UI template registered by the same MCP server, or omit
`template` to open the current template:

```tsx
await window.openai.requestModal({
  template: "ui://widget/details.html",
});
```

<a name="section-2103"></a>

#### File APIs

ChatGPT supports file upload/download helpers as optional `window.openai`
extensions.

| API                                                     | Purpose                                             | Notes                                                                                                                                   |
| ------------------------------------------------------- | --------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `window.openai.uploadFile(file, { library?: boolean })` | Upload a user-selected file and receive a `fileId`. | Pass `{ library: true }` to also save the upload in the user's ChatGPT file library when that library is available to the current user. |
| `window.openai.selectFiles()`                           | Open the file library picker for existing files.    | Returns `[{ fileId, fileName, mimeType }]`. Feature-detect this helper because the file library may not be available to all users.      |
| `window.openai.getFileDownloadUrl({ fileId })`          | Request a temporary download URL for a file.        | Works for files uploaded by the widget, selected from the file library, passed via file params, or returned by tool file references.    |

The ChatGPT file library is optional and may not be available to every user.
Files returned from `window.openai.selectFiles()` are already authorized for
the current plugin when the helper is available. Use the returned `fileId` with
`window.openai.getFileDownloadUrl({ fileId })` or in a tool input that uses
file params.

Upload a user-selected file:

```tsx
const { fileId } = await window.openai.uploadFile(file, {
  library: true,
});
```

Select files that the user already uploaded to ChatGPT:

```tsx
if (window.openai?.selectFiles) {
  const files = await window.openai.selectFiles();
  // [{ fileId, fileName, mimeType }]
}
```

Feature-detect `window.openai.selectFiles` and fall back to
`window.openai.uploadFile` when the file library is unavailable.

Request a temporary download URL:

```tsx
const { downloadUrl } = await window.openai.getFileDownloadUrl({ fileId });
```

<a name="section-2104"></a>

#### Define file inputs

To let ChatGPT pass files to a tool, list each top-level file input in
`_meta["openai/fileParams"]`. Each listed field must resolve to a file object or
an array of file objects.

Every file object schema must declare all four supported properties:

| Property       | Type     | Declare in `properties` | Include in `required` |
| -------------- | -------- | :---------------------: | :-------------------: |
| `download_url` | `string` |           Yes           |          Yes          |
| `file_id`      | `string` |           Yes           |          Yes          |
| `mime_type`    | `string` |           Yes           |          No           |
| `file_name`    | `string` |           Yes           |          No           |

`mime_type` and `file_name` are optional values, but you must declare their
properties in the schema. The **Scan Tools** step and plugin submission reject a
file schema that omits any of the four properties, does not require
`download_url` and `file_id`, marks either optional property as required, or
requires a property other than `download_url` or `file_id`. You can declare
extra optional properties.

This complete tool descriptor accepts one required file input:

```json
{
  "name": "analyze_file",
  "title": "Analyze file",
  "description": "Analyzes a user-provided file without modifying it.",
  "inputSchema": {
    "type": "object",
    "$defs": {
      "OpenAIFile": {
        "type": "object",
        "properties": {
          "download_url": { "type": "string" },
          "file_id": { "type": "string" },
          "mime_type": { "type": "string" },
          "file_name": { "type": "string" }
        },
        "required": ["download_url", "file_id"],
        "additionalProperties": false
      }
    },
    "properties": {
      "file": { "$ref": "#/$defs/OpenAIFile" }
    },
    "required": ["file"]
  },
  "annotations": {
    "readOnlyHint": true,
    "openWorldHint": false,
    "destructiveHint": false
  },
  "_meta": {
    "openai/fileParams": ["file"]
  }
}
```

To accept more than one file, define the top-level field as an array and use the
same file object schema in `items`. The tool can require the top-level file
field independently of the properties required inside each file object.

At runtime, ChatGPT passes file values with snake case fields:

```json
{
  "download_url": "https://...",
  "file_id": "file_...",
  "mime_type": "image/png",
  "file_name": "input.png"
}
```

ChatGPT always includes `download_url` and `file_id`; it may omit `mime_type`
and `file_name`. Use `file_id` as the `fileId` value for
`window.openai.getFileDownloadUrl({ fileId })` when a widget needs a fresh
temporary download URL.

When persisting widget state, use the structured shape (`modelContent`, `privateContent`, `imageIds`) if you want the model to see image IDs during follow-up turns.

<a name="section-2105"></a>

#### Host-backed navigation

The sandbox runtime mirrors navigation history from the iframe into ChatGPT's
UI. Use standard routing APIs, such as React Router, and the host keeps its
navigation controls in sync with your UI.

Router setup with React Router's `BrowserRouter`:

```tsx
import {
  BrowserRouter,
  Routes,
  Route,
  Link,
  useParams,
} from "react-router-dom";
function PizzaListPlugin() {
  const { placeId } = useParams();
  return (
    <main>
      <Link to="/place/pizzeria">Example Pizzeria</Link>
      <p>{placeId ?? "Choose a place"}</p>
    </main>
  );
}

export default function PizzaListRouter() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<PizzaListPlugin />}>
          <Route path="place/:placeId" element={<PizzaListPlugin />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
```

Programmatic navigation:

```typescript
import { createElement } from "react";
import { BrowserRouter, useNavigate } from "react-router-dom";
function NavigationExample() {
  const navigate = useNavigate();

  function openDetails(placeId: string) {
    navigate(`place/${placeId}`, { replace: false });
  }

  function closeDetails() {
    navigate("..", { replace: true });
  }

  return createElement(
    "div",
    null,
    createElement(
      "button",
      { onClick: () => openDetails("pizzeria") },
      "Open details"
    ),
    createElement("button", { onClick: closeDetails }, "Close details")
  );
}
```

<a name="section-2106"></a>

#### Tool descriptor parameters

By default, a tool description should include the fields listed [here](https://modelcontextprotocol.io/specification/2025-06-18/server/tools#tool).

Declare `outputSchema` for any tool that returns `structuredContent`. The
schema should describe the exact object your tool returns so clients can
validate results and the model can reason about follow-up tool calls.

<a name="section-2107"></a>

#### `_meta` fields on tool descriptor

Use these `_meta` fields on the tool descriptor. Prefer the MCP Apps standard
key `_meta.ui.resourceUri` for linking a tool to a UI template. ChatGPT supports
OpenAI-specific metadata for compatibility and optional extensions.

| Key                                       |    Placement    | Type         | Limits                                          | Purpose                                                                                                                                                                                                                                                                                     |
| ----------------------------------------- | :-------------: | ------------ | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `_meta["securitySchemes"]`                | Tool descriptor | array        | None                                            | Back-compat mirror for clients that only read `_meta`.                                                                                                                                                                                                                                      |
| `_meta.ui.resourceUri`                    | Tool descriptor | string (URI) | None                                            | Standard resource URI for the UI template.                                                                                                                                                                                                                                                  |
| `_meta.ui.visibility`                     | Tool descriptor | string[]     | default `["model", "app"]`                      | Controls whether a tool is available to the model, the UI, or both. The `app` value is the MCP Apps protocol identifier for UI.                                                                                                                                                             |
| `_meta["openai/outputTemplate"]`          | Tool descriptor | string (URI) | None                                            | OpenAI-specific optional/compatibility alias for `_meta.ui.resourceUri` in ChatGPT.                                                                                                                                                                                                         |
| `_meta["openai/profile"]`                 | Tool descriptor | boolean      | Optional; only `true` designates a profile tool | Identifies the authenticated, read-only tool that returns the current profile. Implement it to help users recognize and manage multiple connected accounts. Users can connect multiple accounts without it. See [Support multiple accounts](https://developers.openai.com/plugins/build/auth#support-multiple-accounts). |
| `_meta["openai/widgetAccessible"]`        | Tool descriptor | boolean      | default `false`                                 | OpenAI-specific compatibility field used by existing UI integrations; prefer `_meta.ui.visibility` + `tools/call`.                                                                                                                                                                          |
| `_meta["openai/visibility"]`              | Tool descriptor | string       | `public` (default) or `private`                 | OpenAI-specific compatibility field used by existing UI integrations; prefer `_meta.ui.visibility`.                                                                                                                                                                                         |
| `_meta["openai/toolInvocation/invoking"]` | Tool descriptor | string       | ≤ 64 chars                                      | Short status text while the tool runs.                                                                                                                                                                                                                                                      |
| `_meta["openai/toolInvocation/invoked"]`  | Tool descriptor | string       | ≤ 64 chars                                      | Short status text after the tool completes.                                                                                                                                                                                                                                                 |
| `_meta["openai/fileParams"]`              | Tool descriptor | string[]     | None                                            | List of top-level input fields that represent files. Each field receives `{ download_url, file_id, mime_type?, file_name? }`.                                                                                                                                                               |

The Go resource examples use `github.com/modelcontextprotocol/go-sdk/mcp` at version `v1.8.0`. Save your bundled MCP Apps browser component as `widget.js` in the project directory, then run the Go server from that directory.

The Ruby resource examples require the `mcp` gem at version `1.10.0` and your bundled MCP Apps browser component saved as `widget.js` in the project directory. Run the Ruby server from that directory.

Example:

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
const server = new McpServer({ name: "docs-example", version: "1.0.0" });

// Local example data; replace this with your application data.
async function performSearch(query: string) {
  const documents = [
    {
      id: "intro",
      title: "Introduction to Acme",
      url: "https://example.com/intro",
    },
  ];
  return documents.filter((document) =>
    document.title.toLowerCase().includes(query.toLowerCase())
  );
}

import { registerAppTool } from "@modelcontextprotocol/ext-apps/server";
import { z } from "zod";

registerAppTool(
  server,
  "search",
  {
    title: "Public Search",
    description: "Search public documents.",
    inputSchema: { q: z.string() },
    outputSchema: {
      results: z.array(
        z.object({
          id: z.string(),
          title: z.string(),
          url: z.string(),
        })
      ),
    },
    _meta: {
      securitySchemes: [
        { type: "noauth" },
        { type: "oauth2", scopes: ["search.read"] },
      ],
      ui: { resourceUri: "ui://widget/story.html" },
      // Optional compatibility alias (ChatGPT only):
      // "openai/outputTemplate": "ui://widget/story.html",
      "openai/toolInvocation/invoking": "Searching…",
      "openai/toolInvocation/invoked": "Results ready",
    },
  },
  async ({ q }) => {
    const results = await performSearch(q);

    return {
      structuredContent: { results },
      content: [{ type: "text", text: `Found ${results.length} results.` }],
    };
  }
);
```

```python
# From src/content/platform/python-examples, after installing TypeScript dependencies
# ../typescript-examples/node_modules/.bin/esbuild \
#   ../typescript-examples/support/result-widget.ts \
#   --bundle --format=esm --outfile=widget.js
import re
from pathlib import Path

import uvicorn
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.lowlevel.helper_types import ReadResourceContents
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import AnyUrl
from starlette.applications import Starlette
from starlette.routing import Route

server = Server("docs-example", version="1.0.0")

WIDGET_URI = "ui://widget/story.html"
MIME_TYPE = "text/html;profile=mcp-app"


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="search",
            title="Public Search",
            description="Search public documents.",
            inputSchema={
                "type": "object",
                "properties": {"q": {"type": "string"}},
                "required": ["q"],
                "additionalProperties": False,
            },
            _meta={
                "securitySchemes": [
                    {"type": "noauth"},
                    {"type": "oauth2", "scopes": ["search.read"]},
                ],
                "ui": {"resourceUri": WIDGET_URI},
                "openai/toolInvocation/invoking": "Searching…",
                "openai/toolInvocation/invoked": "Results ready",
            },
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> types.CallToolResult:
    if name != "search":
        raise ValueError(f"Unknown tool: {name}")
    query = arguments.get("q")
    if not isinstance(query, str):
        raise ValueError("q must be a string")
    # Public example data; these security scheme hints do not implement OAuth.
    documents = [
        {
            "id": "intro",
            "title": "Introduction to Acme",
            "url": "https://example.com/intro",
        }
    ]
    results = [
        item for item in documents if query.casefold() in item["title"].casefold()
    ]
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=f"Found {len(results)} results.")],
        structuredContent={"results": results},
    )


# Build support/result-widget.ts as widget.js in the working directory first.
def load_widget() -> str:
    script = Path("widget.js").read_text(encoding="utf-8")
    if not script.strip():
        raise ValueError("widget.js must contain the built browser component")
    escaped = re.sub(r"</script", lambda _: r"<\/script", script, flags=re.IGNORECASE)
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<title>Tool result</title><body><div id="root"></div>'
        f'<script type="module">{escaped}</script></body></html>'
    )


@server.list_resources()
async def list_resources() -> list[types.Resource]:
    return [types.Resource(name="widget", uri=AnyUrl(WIDGET_URI), mimeType=MIME_TYPE)]


@server.read_resource()
async def read_resource(uri: AnyUrl) -> list[ReadResourceContents]:
    if str(uri) != WIDGET_URI:
        raise ValueError(f"Unknown resource: {uri}")
    return [ReadResourceContents(content=load_widget(), mime_type=MIME_TYPE)]


# For an HTTPS tunnel, stop this server and append your tunnel's exact
# hostname to allowed_hosts below, for example "your-tunnel.ngrok.app".
# Use only the hostname, without https://, a path, or a wildcard. Keep the
# loopback entries for local testing. Update the hostname if the tunnel changes.
# Restart from src/content/platform/python-examples with:
# python apps-sdk-reference/meta-fields-on-tool-descriptor.py
# Connect ChatGPT to the tunnel's HTTPS URL with /mcp appended.
# Keep allowed_origins restricted to trusted browser origins. ChatGPT's server
# connection does not require adding the tunnel URL to allowed_origins.
# Keep DNS-rebinding protection enabled; other hostnames must stay rejected.
sessions = StreamableHTTPSessionManager(
    server,
    json_response=True,
    stateless=True,
    security_settings=TransportSecuritySettings(
        allowed_hosts=["127.0.0.1:*", "localhost:*"],
        allowed_origins=["http://localhost:6274", "http://127.0.0.1:6274"],
    ),
)


class McpEndpoint:
    async def __call__(self, scope, receive, send):
        await sessions.handle_request(scope, receive, send)


app = Starlette(
    lifespan=lambda app: sessions.run(),
    routes=[Route("/mcp", McpEndpoint(), methods=["GET", "POST", "DELETE"])],
)


if __name__ == "__main__":
    load_widget()  # Fail before serving if the browser asset is missing.
    uvicorn.run(app, host="127.0.0.1", port=3000)
```

```go
package main

import (
	"context"
	"fmt"
	"github.com/modelcontextprotocol/go-sdk/mcp"
	"log"
	"os"
	"regexp"
	"strings"
)

type searchInput struct {
	Q string `json:"q"`
}
type document struct {
	ID    string `json:"id"`
	Title string `json:"title"`
	URL   string `json:"url"`
}
type searchOutput struct {
	Results []document `json:"results"`
}

func main() {
	server := mcp.NewServer(&mcp.Implementation{Name: "docs-example", Version: "1.0.0"}, nil)
	mcp.AddTool(server, &mcp.Tool{Name: "search", Title: "Public Search", Description: "Search public documents.", Meta: mcp.Meta{
		"securitySchemes": []map[string]any{{"type": "noauth"}, {"type": "oauth2", "scopes": []string{"search.read"}}},
		"ui":              map[string]any{"resourceUri": "ui://widget/story.html"}, "openai/toolInvocation/invoking": "Searching…", "openai/toolInvocation/invoked": "Results ready",
	}}, func(_ context.Context, _ *mcp.CallToolRequest, input searchInput) (*mcp.CallToolResult, searchOutput, error) {
		// Local example data; replace this with your application data.
		documents := []document{{ID: "intro", Title: "Introduction to Acme", URL: "https://example.com/intro"}}
		found := []document{}
		for _, item := range documents {
			if strings.Contains(strings.ToLower(item.Title), strings.ToLower(input.Q)) {
				found = append(found, item)
			}
		}
		return &mcp.CallToolResult{Content: []mcp.Content{&mcp.TextContent{Text: fmt.Sprintf("Found %d results.", len(found))}}}, searchOutput{Results: found}, nil
	})
	// Build the browser component first, then run from the project root.
	script, err := os.ReadFile("widget.js")
	if err != nil {
		log.Fatal(err)
	}
	escaped := regexp.MustCompile(`(?i)</script`).ReplaceAllLiteralString(string(script), `<\/script`)
	html := `<!doctype html><html lang="en"><meta charset="utf-8"><title>Tool result</title><body><div id="root"></div><script type="module">` + escaped + `</script></body></html>`
	server.AddResource(&mcp.Resource{URI: "ui://widget/story.html", Name: "widget", MIMEType: "text/html;profile=mcp-app"}, func(context.Context, *mcp.ReadResourceRequest) (*mcp.ReadResourceResult, error) {
		return &mcp.ReadResourceResult{Contents: []*mcp.ResourceContents{{URI: "ui://widget/story.html", MIMEType: "text/html;profile=mcp-app", Text: html}}}, nil
	})
	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpStatelessServerFeatures;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.HttpServletStatelessServerTransport;
import io.modelcontextprotocol.spec.McpSchema;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

// UI asset build from src/content/platform/java-examples:
// ../typescript-examples/node_modules/.bin/esbuild \
//   ../typescript-examples/support/result-widget.ts \
//   --bundle --format=esm --outfile=widget.js
public final class AppsSdkReferenceToolDescriptorExample {
  public static void main(String[] args) throws Exception {
    var json = JsonMapper.builder().build();
    var mapper = new JacksonMcpJsonMapper(json);
    var transport =
        HttpServletStatelessServerTransport.builder()
            .jsonMapper(mapper)
            .messageEndpoint("/mcp")
            .securityValidator(
                DefaultServerTransportSecurityValidator.builder()
                    .allowedHosts(List.of("localhost:*", "127.0.0.1:*"))
                    .allowedOrigins(List.of("http://localhost:6274", "http://127.0.0.1:6274"))
                    .build())
            .build();
    // Build support/result-widget.ts as widget.js in the working directory first.
    String script = Files.readString(Path.of("widget.js"));
    if (script.isBlank())
      throw new IllegalArgumentException("widget.js must contain the built browser component");
    String escaped =
        Pattern.compile("</script", Pattern.CASE_INSENSITIVE)
            .matcher(script)
            .replaceAll(Matcher.quoteReplacement("<\\/script"));
    String html =
        "<!doctype html><html lang=\"en\"><meta charset=\"utf-8\"><title>Tool"
            + " result</title><body><div id=\"root\"></div><script type=\"module\">"
            + escaped
            + "</script></body></html>";
    var resource =
        McpSchema.Resource.builder()
            .name("widget")
            .uri("ui://widget/story.html")
            .mimeType("text/html;profile=mcp-app")
            .build();
    var tool =
        McpSchema.Tool.builder()
            .name("search")
            .title("Public Search")
            .description("Search public documents.")
            .inputSchema(
                mapper,
                """
                {"type":"object","properties":{"q":{"type":"string"}},"required":["q"],"additionalProperties":false}
                """)
            // These are discovery hints; this public data example does not implement OAuth.
            .meta(
                Map.of(
                    "securitySchemes",
                    List.of(
                        Map.of("type", "noauth"),
                        Map.of("type", "oauth2", "scopes", List.of("search.read"))),
                    "ui",
                    Map.of("resourceUri", resource.uri()),
                    "openai/toolInvocation/invoking",
                    "Searching…",
                    "openai/toolInvocation/invoked",
                    "Results ready"))
            .build();
    var server =
        McpServer.sync(transport)
            .serverInfo("docs-example", "1.0.0")
            .capabilities(
                McpSchema.ServerCapabilities.builder().tools(false).resources(false, false).build())
            .resources(
                new McpStatelessServerFeatures.SyncResourceSpecification(
                    resource,
                    (exchange, request) ->
                        new McpSchema.ReadResourceResult(
                            List.of(
                                new McpSchema.TextResourceContents(
                                    resource.uri(), resource.mimeType(), html)))))
            .toolCall(
                tool,
                (exchange, request) -> {
                  Object query = request.arguments() == null ? null : request.arguments().get("q");
                  if (!(query instanceof String q))
                    return McpSchema.CallToolResult.builder()
                        .isError(true)
                        .addTextContent("q must be a string")
                        .build();
                  // Public example data; replace with your application's search.
                  var documents =
                      List.of(
                          Map.of(
                              "id",
                              "intro",
                              "title",
                              "Introduction to Acme",
                              "url",
                              "https://example.com/intro"));
                  var results =
                      documents.stream()
                          .filter(
                              item ->
                                  item.get("title")
                                      .toLowerCase(Locale.ROOT)
                                      .contains(q.toLowerCase(Locale.ROOT)))
                          .toList();
                  return McpSchema.CallToolResult.builder()
                      .structuredContent(Map.of("results", results))
                      .addTextContent("Found " + results.size() + " results.")
                      .isError(false)
                      .build();
                })
            .build();
    var httpServer = new org.eclipse.jetty.server.Server();
    var connector = new org.eclipse.jetty.server.ServerConnector(httpServer);
    connector.setHost("127.0.0.1");
    connector.setPort(3000);
    httpServer.addConnector(connector);
    var context = new org.eclipse.jetty.ee10.servlet.ServletContextHandler();
    context.setContextPath("/");
    context.addServlet(new org.eclipse.jetty.ee10.servlet.ServletHolder(transport), "/mcp");
    httpServer.setHandler(context);
    try {
      httpServer.start();
      httpServer.join();
    } finally {
      try {
        server.closeGracefully().block();
      } finally {
        httpServer.stop();
      }
    }
  }
}
```

```csharp
using System.Text.Json;
using System.Text.RegularExpressions;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder();
// Reserve stdout for the MCP transport.
builder.Logging.ClearProviders();
// From ../typescript-examples, run npm ci, then
// npx --no-install esbuild support/result-widget.ts --bundle --format=esm \
//   --outfile=../dotnet-examples/widget.js
// Run this program from the dotnet-examples directory.
string script = await File.ReadAllTextAsync("widget.js");
if (string.IsNullOrWhiteSpace(script))
{
    throw new InvalidOperationException("widget.js must contain the built browser component.");
}
string escaped = Regex.Replace(
    script,
    "</script",
    _ => @"<\/script",
    RegexOptions.IgnoreCase | RegexOptions.CultureInvariant,
    TimeSpan.FromSeconds(1));
string html = "<!doctype html><html lang=\"en\"><meta charset=\"utf-8\">"
    + "<title>Tool result</title><body><div id=\"root\"></div>"
    + "<script type=\"module\">" + escaped + "</script></body></html>";
// Native MCP DTO parsing preserves the schema and exact _meta wire names.
Tool tool = JsonSerializer.Deserialize<Tool>("""
    {
      "name": "search",
      "inputSchema": {
        "type": "object",
        "properties": {
          "q": {
            "type": "string"
          }
        },
        "required": [
          "q"
        ],
        "additionalProperties": false
      },
      "title": "Public Search",
      "description": "Search public documents.",
      "_meta": {
        "securitySchemes": [
          {
            "type": "noauth"
          },
          {
            "type": "oauth2",
            "scopes": [
              "search.read"
            ]
          }
        ],
        "ui": {
          "resourceUri": "ui://widget/story.html"
        },
        "openai/toolInvocation/invoking": "Searching…",
        "openai/toolInvocation/invoked": "Results ready"
      }
    }
    """) ?? throw new InvalidOperationException("Unable to construct the tool descriptor.");
var mcp = builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new() { Name = "docs-example", Version = "1.0.0" };
}).WithStdioServerTransport()
.WithListToolsHandler((request, cancellationToken) => ValueTask.FromResult(new ListToolsResult { Tools = [tool] }))
.WithCallToolHandler((request, cancellationToken) =>
{
    if (request.Params?.Name != "search")
    {
        return ValueTask.FromResult(Error("Unknown tool."));
    }
    if (request.Params.Arguments is not { } arguments ||
        !arguments.TryGetValue("q", out JsonElement query) || query.ValueKind != JsonValueKind.String)
    {
        return ValueTask.FromResult(Error("q must be a string"));
    }
    // Public example data; the security scheme hints do not implement OAuth.
    var documents = new[] { new { id = "intro", title = "Introduction to Acme", url = "https://example.com/intro" } };
    var results = documents.Where(item => item.title.Contains(query.GetString()!, StringComparison.OrdinalIgnoreCase)).ToArray();
    return ValueTask.FromResult(Result(new { results }, $"Found {results.Length} results."));
});
Resource resource = new() { Name = "widget", Uri = "ui://widget/story.html", MimeType = "text/html;profile=mcp-app" };
mcp.WithListResourcesHandler((request, cancellationToken) => ValueTask.FromResult(new ListResourcesResult { Resources = [resource] }))
    .WithReadResourceHandler((request, cancellationToken) =>
    {
        if (request.Params?.Uri != resource.Uri)
        {
            throw new ArgumentException("Unknown widget resource.");
        }
        return ValueTask.FromResult(new ReadResourceResult
        {
            Contents = [new TextResourceContents { Uri = resource.Uri, MimeType = resource.MimeType, Text = html }],
        });
    });
using IHost host = builder.Build();
await host.RunAsync();

// Use the SDK's protocol DTOs; the SDK owns serialization and stdio framing.
static CallToolResult Result(object output, string text) =>
    JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text } },
        structuredContent = output,
        isError = false,
    })) ?? throw new InvalidOperationException("Unable to construct the tool result.");

static CallToolResult Error(string text) =>
    JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text } },
        isError = true,
    })) ?? throw new InvalidOperationException("Unable to construct the error result.");
```

```ruby
require "mcp"

class PublicSearch < MCP::Tool
  tool_name "search"
  title "Public Search"
  description "Search public documents."
  input_schema(properties: { q: { type: "string" } }, required: ["q"])
  output_schema(
    type: "object", properties: {
      results: {
        type: "array",

        items: {
          type: "object",

          properties: {
            id: { type: "string" },
            title: { type: "string" },
            url: { type: "string" }
          },
          required: ["id", "title", "url"]
        }
      }
    }, required: ["results"]
  )
  meta(
    securitySchemes: [
      { type: "noauth" }, {
        type: "oauth2",
        scopes: ["search.read"]
      }
    ],
    ui: { resourceUri: "ui://widget/story.html" },
    "openai/toolInvocation/invoking": "Searching…",
    "openai/toolInvocation/invoked": "Results ready"
  )

  def self.call(q:, server_context:)
    # Local example data; replace this with your application data.
    documents = [
      {
        id: "intro",
        title: "Introduction to Acme",
        url: "https://example.com/intro"
      }
    ]
    results = documents.select { |document| document.fetch(:title).downcase.include?(q.downcase) }
    MCP::Tool::Response.new(
      [
        {
          type: "text",
          text: "Found #{results.length} results."
        }
      ],
      structured_content: { results: results }
    )
  end
end

# Build the browser component first, then run this server from the project root.
script = File.read("widget.js").gsub(%r{</script}i) { '<\/script' }
html = '<!doctype html><html lang="en"><meta charset="utf-8">' \
       '<title>Tool result</title><body><div id="root"></div>' \
       "<script type=\"module\">#{script}</script></body></html>"
resource = MCP::Resource.define(uri: "ui://widget/story.html", name: "widget", mime_type: "text/html;profile=mcp-app") do
  [
    MCP::Resource::TextContents.new(
      uri: "ui://widget/story.html", mime_type: "text/html;profile=mcp-app", text: html
    )
  ]
end

server = MCP::Server.new(
  name: "docs-example", version: "1.0.0", tools: [PublicSearch],
  resources: [resource]
)
MCP::Server::Transports::StdioTransport.new(server).open
```

<a name="section-2108"></a>

#### Annotations

To label a tool as "read-only," use the following
[`ToolAnnotations`
fields](https://modelcontextprotocol.io/specification/2025-11-25/schema#toolannotations)
on the tool descriptor:

| Key               | Type    | Required | Notes                                                                                                                                                                                                                                       |
| ----------------- | ------- | :------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `readOnlyHint`    | boolean | Required | Signal that the tool only retrieves or computes information and doesn't create, update, delete, or send data outside the conversation.                                                                                                      |
| `destructiveHint` | boolean | Required | Declare that the tool may delete or overwrite user data so the host knows to elicit explicit approval first.                                                                                                                                |
| `openWorldHint`   | boolean | Required | Declare that the tool accesses the public internet or open-ended external entities, including through read-only actions such as web search. A bounded private account or workspace isn't open-world solely because it is externally hosted. |
| `idempotentHint`  | boolean | Optional | Declare that calling the tool with the same arguments has no extra effect on its environment.                                                                                                                                               |

These hints only influence how ChatGPT or Codex frames the tool call to the
user; servers must still enforce their own authorization logic.

Example:

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
const server = new McpServer({ name: "docs-example", version: "1.0.0" });

// Local example data; replace this with your application data.
async function fetchSavedRecipes() {
  return [{ id: "pasta", title: "Tomato pasta" }];
}

import { z } from "zod";

server.registerTool(
  "list_saved_recipes",
  {
    title: "List saved recipes",
    description: "Returns the user’s saved recipes without modifying them.",
    inputSchema: {},
    outputSchema: {
      recipes: z.array(
        z.object({
          id: z.string(),
          title: z.string(),
        })
      ),
    },
    annotations: { readOnlyHint: true },
  },
  async () => ({
    content: [],
    structuredContent: { recipes: await fetchSavedRecipes() },
  })
);
```

```python
import json

from mcp import types
from mcp.server.lowlevel import Server

server = Server("docs-example", version="1.0.0")


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="list_saved_recipes",
            title="List saved recipes",
            description="Returns the user's saved recipes without modifying them.",
            inputSchema={
                "type": "object",
                "properties": {},
                "additionalProperties": False,
            },
            outputSchema={
                "type": "object",
                "properties": {
                    "recipes": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string"},
                                "title": {"type": "string"},
                            },
                            "required": ["id", "title"],
                        },
                    }
                },
                "required": ["recipes"],
            },
            annotations=types.ToolAnnotations(readOnlyHint=True),
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> types.CallToolResult:
    if name != "list_saved_recipes":
        raise ValueError(f"Unknown tool: {name}")
    # Local example data; replace with your application's saved recipes.
    output = {"recipes": [{"id": "pasta", "title": "Tomato pasta"}]}
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=json.dumps(output))],
        structuredContent=output,
    )
```

```go
package main

import (
	"context"
	"github.com/modelcontextprotocol/go-sdk/mcp"
	"log"
)

type recipe struct {
	ID    string `json:"id"`
	Title string `json:"title"`
}
type recipeOutput struct {
	Recipes []recipe `json:"recipes"`
}

func main() {
	server := mcp.NewServer(&mcp.Implementation{Name: "docs-example", Version: "1.0.0"}, nil)
	mcp.AddTool(server, &mcp.Tool{Name: "list_saved_recipes", Description: "Returns the user's saved recipes without modifying them.", Annotations: &mcp.ToolAnnotations{ReadOnlyHint: true}}, func(context.Context, *mcp.CallToolRequest, struct{}) (*mcp.CallToolResult, recipeOutput, error) {
		// Local example data; replace this with your application data.
		return nil, recipeOutput{Recipes: []recipe{{ID: "pasta", Title: "Tomato pasta"}}}, nil
	})
	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpSyncServer;
import io.modelcontextprotocol.server.transport.StdioServerTransportProvider;
import io.modelcontextprotocol.spec.McpSchema;
import java.io.InputStream;
import java.util.List;
import java.util.Map;

public final class AppsSdkReferenceAnnotationsExample {
  public static McpSyncServer createServer(InputStream input) throws Exception {
    var json = JsonMapper.builder().build();
    var mapper = new JacksonMcpJsonMapper(json);
    var transport = new StdioServerTransportProvider(mapper, input, System.out);
    var tool =
        McpSchema.Tool.builder()
            .name("list_saved_recipes")
            .title("List saved recipes")
            .description("Returns the user's saved recipes without modifying them.")
            .inputSchema(
                mapper,
                """
                {
                  "type": "object",
                  "properties": {},
                  "additionalProperties": false
                }
                """)
            .outputSchema(
                mapper,
                """
                {
                  "type": "object",
                  "properties": {
                    "recipes": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "id": {"type": "string"},
                          "title": {"type": "string"}
                        },
                        "required": ["id", "title"]
                      }
                    }
                  },
                  "required": ["recipes"]
                }
                """)
            .annotations(
                json.readValue(
                    """
                    {"readOnlyHint": true}
                    """,
                    McpSchema.ToolAnnotations.class))
            .build();
    return McpServer.sync(transport)
        .serverInfo("docs-example", "1.0.0")
        .capabilities(McpSchema.ServerCapabilities.builder().tools(false).build())
        .toolCall(
            tool,
            (exchange, request) -> {
              // Local example data; replace with your application's saved recipes.
              var output =
                  Map.of("recipes", List.of(Map.of("id", "pasta", "title", "Tomato pasta")));
              return McpSchema.CallToolResult.builder()
                  .structuredContent(output)
                  .addTextContent(json.valueToTree(output).toString())
                  .isError(false)
                  .build();
            })
        .build();
  }

}
```

```csharp
using System.Text.Json;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder();
// Reserve stdout for the MCP transport.
builder.Logging.ClearProviders();
// Native MCP DTO parsing preserves the schema and exact _meta wire names.
Tool tool = JsonSerializer.Deserialize<Tool>("""
    {
      "name": "list_saved_recipes",
      "inputSchema": {
        "type": "object",
        "properties": {},
        "additionalProperties": false
      },
      "description": "Returns the user's saved recipes without modifying them.",
      "annotations": {
        "readOnlyHint": true
      }
    }
    """) ?? throw new InvalidOperationException("Unable to construct the tool descriptor.");
var mcp = builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new() { Name = "docs-example", Version = "1.0.0" };
}).WithStdioServerTransport()
.WithListToolsHandler((request, cancellationToken) => ValueTask.FromResult(new ListToolsResult { Tools = [tool] }))
.WithCallToolHandler((request, cancellationToken) =>
{
    if (request.Params?.Name != "list_saved_recipes")
    {
        return ValueTask.FromResult(Error("Unknown tool."));
    }
    // Local example data; replace with your application's saved recipes.
    var output = new { recipes = new[] { new { id = "pasta", title = "Tomato pasta" } } };
    return ValueTask.FromResult(Result(output, JsonSerializer.Serialize(output)));
});
using IHost host = builder.Build();
await host.RunAsync();

// Use the SDK's protocol DTOs; the SDK owns serialization and stdio framing.
static CallToolResult Result(object output, string text) =>
    JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text } },
        structuredContent = output,
        isError = false,
    })) ?? throw new InvalidOperationException("Unable to construct the tool result.");

static CallToolResult Error(string text) =>
    JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text } },
        isError = true,
    })) ?? throw new InvalidOperationException("Unable to construct the error result.");
```

```ruby
require "mcp"

class ListSavedRecipes < MCP::Tool
  tool_name "list_saved_recipes"
  description "Returns the user's saved recipes without modifying them."
  input_schema(properties: {})
  output_schema(
    type: "object",
    properties: {
      recipes: {
        type: "array",
        items: {
          type: "object",
          properties: {
            id: { type: "string" },
            title: { type: "string" }
          },
          required: ["id", "title"]
        }
      }
    },
    required: ["recipes"]
  )
  annotations(read_only_hint: true, destructive_hint: nil, idempotent_hint: nil, open_world_hint: nil)

  def self.call(server_context:)
    # Local example data; replace this with your application data.
    MCP::Tool::Response.new(
      [], structured_content: {
        recipes: [
          {
            id: "pasta",
            title: "Tomato pasta"
          }
        ]
      }
    )
  end
end

server = MCP::Server.new(name: "docs-example", version: "1.0.0", tools: [ListSavedRecipes])
MCP::Server::Transports::StdioTransport.new(server).open
```

<a name="section-2109"></a>

#### Component resource `_meta` fields

Set these keys on the resource template that serves your component (`registerResource`). They help ChatGPT describe and frame the rendered iframe without leaking metadata to other clients.

| Key                                        |     Placement     | Type            | Purpose                                                                                                                                                                                                                                                     |
| ------------------------------------------ | :---------------: | --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `_meta.ui.prefersBorder`                   | Resource contents | boolean         | Hint that the component should render inside a bordered card when supported.                                                                                                                                                                                |
| `_meta.ui.csp`                             | Resource contents | object          | Preferred metadata surface for standard widget CSP fields: `connectDomains`, `resourceDomains`, and optional `frameDomains`.                                                                                                                                |
| `_meta.ui.domain`                          | Resource contents | string (origin) | App domain used by ChatGPT for features such as Open in app and link handling. Required when submitting a plugin with UI. After the [origin migration](https://developers.openai.com/plugins/guides/widget-origin-migration), this field no longer selects the widget sandbox subdomain. |
| `_meta["openai/ui"].availableDisplayModes` | Resource contents | string[]        | Supported display modes: `inline`, `fullscreen`, and `pip`. Lets ChatGPT choose a display mode before loading the component.                                                                                                                                |
| `_meta["openai/widgetDescription"]`        | Resource contents | string          | Human-readable summary surfaced to the model when the component loads, reducing redundant assistant narration.                                                                                                                                              |
| `_meta["openai/widgetPrefersBorder"]`      | Resource contents | boolean         | OpenAI-specific compatibility alias for `_meta.ui.prefersBorder` in ChatGPT.                                                                                                                                                                                |
| `_meta["openai/widgetCSP"]`                | Resource contents | object          | Legacy ChatGPT compatibility key for widget CSP metadata. Standard CSP fields are superseded by `_meta.ui.csp`, but `redirect_domains` is still required for trusted `openExternal` destinations.                                                           |
| `_meta["openai/widgetDomain"]`             | Resource contents | string (origin) | OpenAI-specific compatibility alias for `_meta.ui.domain` in ChatGPT.                                                                                                                                                                                       |

Keep the domain metadata set to your app's domain, not its generated sandbox
origin. For remote MCP apps registered with ChatGPT, the generated origin is
derived from the exact configured MCP server URL. The host wrapper exposes it
in `data-mcp-app-origin-generated`; the active iframe can still use the previous
origin during migration. See [Widget origins](https://developers.openai.com/plugins/build/chatgpt-ui#widget-origins).

ChatGPT supports the legacy `_meta["openai/widgetCSP"]` compatibility key with the following snake_case field names:

- `connect_domains`: `string[]`
- `resource_domains`: `string[]`
- `frame_domains?`: `string[]`
- `redirect_domains?`: `string[]`. ChatGPT extension for `window.openai.openExternal` redirect targets.

The standard `_meta.ui.csp` object is generally preferred for new UI and supports:

- `connectDomains`: `string[]`. Domains the widget may contact via fetch/XHR.
- `resourceDomains`: `string[]`. Domains for static assets (images, fonts, scripts, styles).
- `frameDomains?`: `string[]`. Optional list of origins allowed for iframe embeds. By default, widgets can't render subframes. Plugins can embed their own domain, including existing editors and admin interfaces, under the [iframe policy](https://developers.openai.com/plugins/plugin-guidelines#iframes-and-embedded-pages). A justification is required at submission, and iframe use can require additional review or lead to slower approval.

However, `_meta.ui.csp` does not support `redirect_domains` for `window.openai.openExternal(...)` links. To allowlist redirect targets, you must still set `_meta["openai/widgetCSP"].redirect_domains`.

<a name="section-2110"></a>

#### Declare display modes before the UI loads

Set `_meta["openai/ui"].availableDisplayModes` on the resource contents returned
by your server. For a fullscreen-only component, this lets ChatGPT open it in
fullscreen immediately, without showing an inline loading state first.

Return this object in the resource's `contents` array, with `html` set to your
component's HTML:

```ts
const resource = {
  uri: "ui://widget/viewer.html",
  mimeType: "text/html;profile=mcp-app",
  text: html,
  _meta: {
    "openai/ui": {
      availableDisplayModes: ["fullscreen"],
    },
  },
};
```

List every mode your component supports, such as `["inline", "fullscreen"]`.
Keep declaring `availableDisplayModes` during MCP Apps initialization too;
the server declaration supplements that flow, which also supports dynamic
display modes.

<a name="section-2111"></a>

#### Tool results

The server returns these fields in an MCP [`CallToolResult`](https://modelcontextprotocol.io/specification/2025-06-18/schema#calltoolresult).

| Key                 | Type             | Required | Notes                                                                                           |
| ------------------- | ---------------- | -------- | ----------------------------------------------------------------------------------------------- |
| `structuredContent` | object           | Optional | Surfaced to the model and the component. Must match the declared `outputSchema`, when provided. |
| `content`           | `ContentBlock[]` | Required | The model and the component receive these blocks. Use `[]` when there are none.                 |
| `_meta`             | object           | Optional | Delivered only to the component. Hidden from the model.                                         |

Only `structuredContent` and `content` appear in the conversation transcript. The host forwards `_meta` to the component so you can hydrate UI without exposing the data to the model.

Host-provided tool result metadata:

| Key                               |            Placement            | Type   | Purpose                                                                                                                 |
| --------------------------------- | :-----------------------------: | ------ | ----------------------------------------------------------------------------------------------------------------------- |
| `_meta["openai/widgetSessionId"]` | Tool result `_meta` (from host) | string | Stable ID for the currently mounted widget instance; use it to correlate logs and tool calls until the widget unmounts. |

Example:

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
const server = new McpServer({ name: "docs-example", version: "1.0.0" });

// Local example data; replace this with your application data.
function generateZooAnimals(count: number) {
  return Array.from({ length: count }, (_, index) => ({
    id: `animal-${index + 1}`,
    name: `Penguin ${index + 1}`,
    species: "Penguin",
  }));
}

import { registerAppTool } from "@modelcontextprotocol/ext-apps/server";
import { z } from "zod";

registerAppTool(
  server,
  "get_zoo_animals",
  {
    title: "get_zoo_animals",
    inputSchema: { count: z.number().int().min(1).max(20).optional() },
    outputSchema: {
      animals: z.array(
        z.object({
          id: z.string(),
          name: z.string(),
          species: z.string(),
        })
      ),
    },
    _meta: { ui: { resourceUri: "ui://widget/widget.html" } },
  },
  async ({ count = 10 }) => {
    const animals = generateZooAnimals(count);

    return {
      structuredContent: { animals },
      content: [{ type: "text", text: `Here are ${animals.length} animals.` }],
      _meta: {
        allAnimalsById: Object.fromEntries(
          animals.map((animal) => [animal.id, animal])
        ),
      },
    };
  }
);
```

```python
# From src/content/platform/python-examples, after installing TypeScript dependencies
# ../typescript-examples/node_modules/.bin/esbuild \
#   ../typescript-examples/support/result-widget.ts \
#   --bundle --format=esm --outfile=widget.js
import re
from pathlib import Path

import uvicorn
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.lowlevel.helper_types import ReadResourceContents
from mcp.server.streamable_http_manager import StreamableHTTPSessionManager
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import AnyUrl
from starlette.applications import Starlette
from starlette.routing import Route

server = Server("docs-example", version="1.0.0")

WIDGET_URI = "ui://widget/widget.html"
MIME_TYPE = "text/html;profile=mcp-app"


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="get_zoo_animals",
            inputSchema={
                "type": "object",
                "properties": {
                    "count": {"type": "integer", "minimum": 1, "maximum": 20}
                },
                "additionalProperties": False,
            },
            _meta={"ui": {"resourceUri": WIDGET_URI}},
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> types.CallToolResult:
    if name != "get_zoo_animals":
        raise ValueError(f"Unknown tool: {name}")
    count = arguments.get("count", 10)
    if type(count) is not int or not 1 <= count <= 20:
        raise ValueError("count must be an integer between 1 and 20")
    # Local example data; replace with your application's zoo data.
    animals = [
        {"id": f"animal-{i}", "name": f"Penguin {i}", "species": "Penguin"}
        for i in range(1, count + 1)
    ]
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=f"Here are {count} animals.")],
        structuredContent={"animals": animals},
        # Only the component receives this metadata; the model sees content above.
        _meta={"allAnimalsById": {animal["id"]: animal for animal in animals}},
    )


# Build support/result-widget.ts as widget.js in the working directory first.
def load_widget() -> str:
    script = Path("widget.js").read_text(encoding="utf-8")
    if not script.strip():
        raise ValueError("widget.js must contain the built browser component")
    escaped = re.sub(r"</script", lambda _: r"<\/script", script, flags=re.IGNORECASE)
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<title>Tool result</title><body><div id="root"></div>'
        f'<script type="module">{escaped}</script></body></html>'
    )


@server.list_resources()
async def list_resources() -> list[types.Resource]:
    return [types.Resource(name="widget", uri=AnyUrl(WIDGET_URI), mimeType=MIME_TYPE)]


@server.read_resource()
async def read_resource(uri: AnyUrl) -> list[ReadResourceContents]:
    if str(uri) != WIDGET_URI:
        raise ValueError(f"Unknown resource: {uri}")
    return [ReadResourceContents(content=load_widget(), mime_type=MIME_TYPE)]


# For an HTTPS tunnel, stop this server and append your tunnel's exact
# hostname to allowed_hosts below, for example "your-tunnel.ngrok.app".
# Use only the hostname, without https://, a path, or a wildcard. Keep the
# loopback entries for local testing. Update the hostname if the tunnel changes.
# Restart from src/content/platform/python-examples with:
# python apps-sdk-reference/tool-results.py
# Connect ChatGPT to the tunnel's HTTPS URL with /mcp appended.
# Keep allowed_origins restricted to trusted browser origins. ChatGPT's server
# connection does not require adding the tunnel URL to allowed_origins.
# Keep DNS-rebinding protection enabled; other hostnames must stay rejected.
sessions = StreamableHTTPSessionManager(
    server,
    json_response=True,
    stateless=True,
    security_settings=TransportSecuritySettings(
        allowed_hosts=["127.0.0.1:*", "localhost:*"],
        allowed_origins=["http://localhost:6274", "http://127.0.0.1:6274"],
    ),
)


class McpEndpoint:
    async def __call__(self, scope, receive, send):
        await sessions.handle_request(scope, receive, send)


app = Starlette(
    lifespan=lambda app: sessions.run(),
    routes=[Route("/mcp", McpEndpoint(), methods=["GET", "POST", "DELETE"])],
)


if __name__ == "__main__":
    load_widget()  # Fail before serving if the browser asset is missing.
    uvicorn.run(app, host="127.0.0.1", port=3000)
```

```go
package main

import (
	"context"
	"fmt"
	"log"
	"os"
	"regexp"

	"github.com/modelcontextprotocol/go-sdk/mcp"
)

type zooInput struct {
	Count *int `json:"count,omitempty"`
}
type animal struct {
	ID      string `json:"id"`
	Name    string `json:"name"`
	Species string `json:"species"`
}
type zooOutput struct {
	Animals []animal `json:"animals"`
}

func main() {
	server := mcp.NewServer(&mcp.Implementation{Name: "docs-example", Version: "1.0.0"}, nil)
	mcp.AddTool(server, &mcp.Tool{Name: "get_zoo_animals", Meta: mcp.Meta{"ui": map[string]any{"resourceUri": "ui://widget/widget.html"}}, InputSchema: map[string]any{"type": "object", "properties": map[string]any{"count": map[string]any{"type": "integer", "minimum": 1, "maximum": 20}}}}, func(_ context.Context, _ *mcp.CallToolRequest, input zooInput) (*mcp.CallToolResult, zooOutput, error) {
		count := 10
		if input.Count != nil {
			count = *input.Count
		}
		// Local example data; replace this with your application data.
		animals := []animal{}
		byID := map[string]animal{}
		for i := 1; i <= count; i++ {
			value := animal{ID: fmt.Sprintf("animal-%d", i), Name: fmt.Sprintf("Penguin %d", i), Species: "Penguin"}
			animals = append(animals, value)
			byID[value.ID] = value
		}
		return &mcp.CallToolResult{Content: []mcp.Content{&mcp.TextContent{Text: fmt.Sprintf("Here are %d animals.", count)}}, Meta: mcp.Meta{"allAnimalsById": byID}}, zooOutput{Animals: animals}, nil
	})
	// Build the browser component first, then run from the project root.
	script, err := os.ReadFile("widget.js")
	if err != nil {
		log.Fatal(err)
	}
	escaped := regexp.MustCompile(`(?i)</script`).ReplaceAllLiteralString(string(script), `<\/script`)
	html := `<!doctype html><html lang="en"><meta charset="utf-8"><title>Tool result</title><body><div id="root"></div><script type="module">` + escaped + `</script></body></html>`
	server.AddResource(&mcp.Resource{URI: "ui://widget/widget.html", Name: "widget", MIMEType: "text/html;profile=mcp-app"}, func(context.Context, *mcp.ReadResourceRequest) (*mcp.ReadResourceResult, error) {
		return &mcp.ReadResourceResult{Contents: []*mcp.ResourceContents{{URI: "ui://widget/widget.html", MIMEType: "text/html;profile=mcp-app", Text: html}}}, nil
	})
	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpStatelessServerFeatures;
import io.modelcontextprotocol.server.transport.DefaultServerTransportSecurityValidator;
import io.modelcontextprotocol.server.transport.HttpServletStatelessServerTransport;
import io.modelcontextprotocol.spec.McpSchema;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

// UI asset build from src/content/platform/java-examples:
// ../typescript-examples/node_modules/.bin/esbuild \
//   ../typescript-examples/support/result-widget.ts \
//   --bundle --format=esm --outfile=widget.js
public final class AppsSdkReferenceToolResultsExample {
  public static void main(String[] args) throws Exception {
    var json = JsonMapper.builder().build();
    var mapper = new JacksonMcpJsonMapper(json);
    var transport =
        HttpServletStatelessServerTransport.builder()
            .jsonMapper(mapper)
            .messageEndpoint("/mcp")
            .securityValidator(
                DefaultServerTransportSecurityValidator.builder()
                    .allowedHosts(List.of("localhost:*", "127.0.0.1:*"))
                    .allowedOrigins(List.of("http://localhost:6274", "http://127.0.0.1:6274"))
                    .build())
            .build();
    // Build support/result-widget.ts as widget.js in the working directory first.
    String script = Files.readString(Path.of("widget.js"));
    if (script.isBlank())
      throw new IllegalArgumentException("widget.js must contain the built browser component");
    String escaped =
        Pattern.compile("</script", Pattern.CASE_INSENSITIVE)
            .matcher(script)
            .replaceAll(Matcher.quoteReplacement("<\\/script"));
    String html =
        "<!doctype html><html lang=\"en\"><meta charset=\"utf-8\"><title>Tool"
            + " result</title><body><div id=\"root\"></div><script type=\"module\">"
            + escaped
            + "</script></body></html>";
    var resource =
        McpSchema.Resource.builder()
            .name("widget")
            .uri("ui://widget/widget.html")
            .mimeType("text/html;profile=mcp-app")
            .build();
    var tool =
        McpSchema.Tool.builder()
            .name("get_zoo_animals")
            .inputSchema(
                mapper,
                """
                {"type":"object","properties":{"count":{"type":"integer","minimum":1,"maximum":20}},"additionalProperties":false}
                """)
            .meta(Map.of("ui", Map.of("resourceUri", resource.uri())))
            .build();
    var server =
        McpServer.sync(transport)
            .serverInfo("docs-example", "1.0.0")
            .capabilities(
                McpSchema.ServerCapabilities.builder().tools(false).resources(false, false).build())
            .resources(
                new McpStatelessServerFeatures.SyncResourceSpecification(
                    resource,
                    (exchange, request) ->
                        new McpSchema.ReadResourceResult(
                            List.of(
                                new McpSchema.TextResourceContents(
                                    resource.uri(), resource.mimeType(), html)))))
            .toolCall(
                tool,
                (exchange, request) -> {
                  Object raw =
                      request.arguments() == null
                          ? 10
                          : request.arguments().getOrDefault("count", 10);
                  // Reject fractional values, strings, booleans and null, as well as out-of-range
                  // counts.
                  Integer count = animalCount(raw);
                  if (count == null)
                    return McpSchema.CallToolResult.builder()
                        .isError(true)
                        .addTextContent("count must be an integer between 1 and 20")
                        .build();
                  // Local example data; replace with your application's zoo data.
                  var animals = new ArrayList<Map<String, String>>();
                  var byId = new LinkedHashMap<String, Map<String, String>>();
                  for (int i = 1; i <= count; i++) {
                    var animal =
                        Map.of("id", "animal-" + i, "name", "Penguin " + i, "species", "Penguin");
                    animals.add(animal);
                    byId.put(animal.get("id"), animal);
                  }
                  return McpSchema.CallToolResult.builder()
                      .structuredContent(Map.of("animals", animals))
                      .addTextContent("Here are " + count + " animals.")
                      // Component-only metadata stays separate from model-visible content.
                      .meta(Map.of("allAnimalsById", byId))
                      .isError(false)
                      .build();
                })
            .build();
    var httpServer = new org.eclipse.jetty.server.Server();
    var connector = new org.eclipse.jetty.server.ServerConnector(httpServer);
    connector.setHost("127.0.0.1");
    connector.setPort(3000);
    httpServer.addConnector(connector);
    var context = new org.eclipse.jetty.ee10.servlet.ServletContextHandler();
    context.setContextPath("/");
    context.addServlet(new org.eclipse.jetty.ee10.servlet.ServletHolder(transport), "/mcp");
    httpServer.setHandler(context);
    try {
      httpServer.start();
      httpServer.join();
    } finally {
      try {
        server.closeGracefully().block();
      } finally {
        httpServer.stop();
      }
    }
  }

  static Integer animalCount(Object value) {
    if (!(value instanceof Number)) return null;
    try {
      int count = new java.math.BigDecimal(value.toString()).intValueExact();
      return count >= 1 && count <= 20 ? count : null;
    } catch (NumberFormatException | ArithmeticException error) {
      return null;
    }
  }
}
```

```csharp
using System.Text.Json;
using System.Text.RegularExpressions;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder();
// Reserve stdout for the MCP transport.
builder.Logging.ClearProviders();
// From ../typescript-examples, run npm ci, then
// npx --no-install esbuild support/result-widget.ts --bundle --format=esm \
//   --outfile=../dotnet-examples/widget.js
// Run this program from the dotnet-examples directory.
string script = await File.ReadAllTextAsync("widget.js");
if (string.IsNullOrWhiteSpace(script))
{
    throw new InvalidOperationException("widget.js must contain the built browser component.");
}
string escaped = Regex.Replace(
    script,
    "</script",
    _ => @"<\/script",
    RegexOptions.IgnoreCase | RegexOptions.CultureInvariant,
    TimeSpan.FromSeconds(1));
string html = "<!doctype html><html lang=\"en\"><meta charset=\"utf-8\">"
    + "<title>Tool result</title><body><div id=\"root\"></div>"
    + "<script type=\"module\">" + escaped + "</script></body></html>";
// Native MCP DTO parsing preserves the schema and exact _meta wire names.
Tool tool = JsonSerializer.Deserialize<Tool>("""
    {
      "name": "get_zoo_animals",
      "inputSchema": {
        "type": "object",
        "properties": {
          "count": {
            "type": "integer",
            "minimum": 1,
            "maximum": 20
          }
        },
        "additionalProperties": false
      },
      "_meta": {
        "ui": {
          "resourceUri": "ui://widget/widget.html"
        }
      }
    }
    """) ?? throw new InvalidOperationException("Unable to construct the tool descriptor.");
var mcp = builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new() { Name = "docs-example", Version = "1.0.0" };
}).WithStdioServerTransport()
.WithListToolsHandler((request, cancellationToken) => ValueTask.FromResult(new ListToolsResult { Tools = [tool] }))
.WithCallToolHandler((request, cancellationToken) =>
{
    if (request.Params?.Name != "get_zoo_animals")
    {
        return ValueTask.FromResult(Error("Unknown tool."));
    }
    int count = 10;
    if (request.Params.Arguments is { } arguments && arguments.TryGetValue("count", out JsonElement value) &&
        (value.ValueKind != JsonValueKind.Number || !value.TryGetInt32(out count) || count < 1 || count > 20))
    {
        return ValueTask.FromResult(Error("count must be an integer between 1 and 20"));
    }
    // Local example data; replace with your application's zoo data.
    var animals = Enumerable.Range(1, count)
        .Select(i => new { id = $"animal-{i}", name = $"Penguin {i}", species = "Penguin" }).ToArray();
    // Component-only metadata stays separate from model-visible content.
    var metadata = new { allAnimalsById = animals.ToDictionary(animal => animal.id) };
    return ValueTask.FromResult(Result(new { animals }, $"Here are {count} animals.", metadata));
});
Resource resource = new() { Name = "widget", Uri = "ui://widget/widget.html", MimeType = "text/html;profile=mcp-app" };
mcp.WithListResourcesHandler((request, cancellationToken) => ValueTask.FromResult(new ListResourcesResult { Resources = [resource] }))
    .WithReadResourceHandler((request, cancellationToken) =>
    {
        if (request.Params?.Uri != resource.Uri)
        {
            throw new ArgumentException("Unknown widget resource.");
        }
        return ValueTask.FromResult(new ReadResourceResult
        {
            Contents = [new TextResourceContents { Uri = resource.Uri, MimeType = resource.MimeType, Text = html }],
        });
    });
using IHost host = builder.Build();
await host.RunAsync();

// Use the SDK's protocol DTOs; the SDK owns serialization and stdio framing.
static CallToolResult Result(object output, string text, object? metadata = null) =>
    JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text } },
        structuredContent = output,
        _meta = metadata,
        isError = false,
    })) ?? throw new InvalidOperationException("Unable to construct the tool result.");

static CallToolResult Error(string text) =>
    JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text } },
        isError = true,
    })) ?? throw new InvalidOperationException("Unable to construct the error result.");
```

```ruby
require "mcp"

class ZooAnimals < MCP::Tool
  tool_name "get_zoo_animals"
  input_schema(
    properties: {
      count: {
        type: "integer",
        minimum: 1,
        maximum: 20
      }
    }
  )
  output_schema(
    type: "object", properties: {
      animals: {
        type: "array",

        items: {
          type: "object",

          properties: {
            id: { type: "string" },
            name: { type: "string" },
            species: { type: "string" }
          },
          required: ["id", "name", "species"]
        }
      }
    }, required: ["animals"]
  )
  meta(ui: { resourceUri: "ui://widget/widget.html" })

  def self.call(server_context:, count: 10)
    # Local example data; replace this with your application data.
    animals = Array.new(count) do |index|
      {
        id: "animal-#{index + 1}",
        name: "Penguin #{index + 1}",
        species: "Penguin"
      }
    end
    MCP::Tool::Response.new(
      [
        {
          type: "text",
          text: "Here are #{animals.length} animals."
        }
      ],
      structured_content: { animals: animals },
      meta: { allAnimalsById: animals.to_h { |animal| [animal.fetch(:id), animal] } }
    )
  end
end

# Build the browser component first, then run this server from the project root.
script = File.read("widget.js").gsub(%r{</script}i) { '<\/script' }
html = '<!doctype html><html lang="en"><meta charset="utf-8">' \
       '<title>Tool result</title><body><div id="root"></div>' \
       "<script type=\"module\">#{script}</script></body></html>"
resource = MCP::Resource.define(uri: "ui://widget/widget.html", name: "widget", mime_type: "text/html;profile=mcp-app") do
  [
    MCP::Resource::TextContents.new(
      uri: "ui://widget/widget.html", mime_type: "text/html;profile=mcp-app", text: html
    )
  ]
end

server = MCP::Server.new(
  name: "docs-example", version: "1.0.0", tools: [ZooAnimals],
  resources: [resource]
)
MCP::Server::Transports::StdioTransport.new(server).open
```

<a name="section-2112"></a>

#### Error tool result

To return an error on the tool result, use the following `_meta` key:

| Key                             | Purpose      | Type               | Notes                                                    |
| ------------------------------- | ------------ | ------------------ | -------------------------------------------------------- |
| `_meta["mcp/www_authenticate"]` | Error result | string or string[] | RFC 7235 `WWW-Authenticate` challenges to trigger OAuth. |

<a name="section-2113"></a>

#### `_meta` fields the client provides

| Key                            | When provided           | Type            | Purpose                                                                                      |
| ------------------------------ | ----------------------- | --------------- | -------------------------------------------------------------------------------------------- |
| `_meta["openai/locale"]`       | Initialize + tool calls | string (BCP 47) | Requested locale (older clients may send `_meta["webplus/i18n"]`).                           |
| `_meta["openai/userAgent"]`    | Tool calls              | string          | Optional, best-effort user agent hint for analytics or formatting.                           |
| `_meta["openai/userLocation"]` | Tool calls              | object          | Coarse location hint (`city`, `region`, `country`, `timezone`, `longitude`, `latitude`).     |
| `_meta["openai/subject"]`      | Tool calls              | string          | Anonymized user id sent to MCP servers for the purposes of rate limiting and identification  |
| `_meta["openai/session"]`      | Tool calls              | string          | Anonymized conversation id for correlating tool calls within the same ChatGPT session.       |
| `_meta["openai/organization"]` | Tool calls              | string          | Anonymized organization id associated with the current ChatGPT organization, when available. |

Operation-phase `_meta["openai/userAgent"]` and `_meta["openai/userLocation"]` are hints only; servers should never rely on them for authorization decisions and must tolerate their absence. Treat `_meta["openai/userAgent"]` as optional, best-effort metadata rather than a stable way to detect which host surface is calling your server.

Example:

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
const server = new McpServer({ name: "docs-example", version: "1.0.0" });

// Local example data; replace this with your application data.
async function findNearbyCafes(city: unknown) {
  return city === "San Francisco"
    ? [{ name: "Example Cafe", address: "123 Example Street, San Francisco" }]
    : [];
}

function formatIntro(locale: unknown, city: unknown) {
  const location = typeof city === "string" ? city : "your area";
  return locale === "es" ? `Cafés en ${location}` : `Cafes in ${location}`;
}

import { z } from "zod";

server.registerTool(
  "recommend_cafe",
  {
    title: "Recommend a cafe",
    inputSchema: {},
    outputSchema: {
      cafes: z.array(
        z.object({
          name: z.string(),
          address: z.string(),
        })
      ),
    },
  },
  async (_args, { _meta }) => {
    const locale = _meta?.["openai/locale"] ?? "en";
    const userLocation = _meta?.["openai/userLocation"];
    const location =
      typeof userLocation === "object" &&
      userLocation !== null &&
      "city" in userLocation
        ? userLocation.city
        : undefined;
    const cafes = await findNearbyCafes(location);

    return {
      content: [{ type: "text", text: formatIntro(locale, location) }],
      structuredContent: { cafes },
    };
  }
);
```

```python
from mcp import types
from mcp.server.lowlevel import Server

server = Server("docs-example", version="1.0.0")


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="recommend_cafe",
            title="Recommend a cafe",
            inputSchema={
                "type": "object",
                "properties": {},
                "additionalProperties": False,
            },
            outputSchema={
                "type": "object",
                "properties": {
                    "cafes": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "name": {"type": "string"},
                                "address": {"type": "string"},
                            },
                            "required": ["name", "address"],
                        },
                    }
                },
                "required": ["cafes"],
            },
        )
    ]


def recommend_cafe(meta: dict) -> types.CallToolResult:
    # Client metadata is only a hint. Never use locale or location for authorization.
    locale = meta.get("openai/locale")
    location = meta.get("openai/userLocation")
    city = location.get("city") if isinstance(location, dict) else None
    if not isinstance(city, str) or not city.strip():
        city = "your area"
    cafes = []
    # Local example data; replace with your application's cafe search.
    if city == "San Francisco":
        cafes.append(
            {"name": "Example Cafe", "address": "123 Example Street, San Francisco"}
        )
    prefix = "Cafés en " if locale == "es" else "Cafes in "
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=prefix + city)],
        structuredContent={"cafes": cafes},
    )


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> types.CallToolResult:
    if name != "recommend_cafe":
        raise ValueError(f"Unknown tool: {name}")
    meta = server.request_context.meta
    return recommend_cafe(meta.model_dump() if meta is not None else {})
```

```go
package main

import (
	"context"
	"github.com/modelcontextprotocol/go-sdk/mcp"
	"log"
)

type cafe struct {
	Name    string `json:"name"`
	Address string `json:"address"`
}
type cafeOutput struct {
	Cafes []cafe `json:"cafes"`
}

func main() {
	server := mcp.NewServer(&mcp.Implementation{Name: "docs-example", Version: "1.0.0"}, nil)
	mcp.AddTool(server, &mcp.Tool{Name: "recommend_cafe"}, func(_ context.Context, request *mcp.CallToolRequest, _ struct{}) (*mcp.CallToolResult, cafeOutput, error) {
		meta := request.Params.Meta
		locale, _ := meta["openai/locale"].(string)
		city := "your area"
		if location, ok := meta["openai/userLocation"].(map[string]any); ok {
			if value, ok := location["city"].(string); ok {
				city = value
			}
		}
		// Local example data; replace this with your application data.
		cafes := []cafe{}
		if city == "San Francisco" {
			cafes = append(cafes, cafe{Name: "Example Cafe", Address: "123 Example Street, San Francisco"})
		}
		text := "Cafes in " + city
		if locale == "es" {
			text = "Cafés en " + city
		}
		return &mcp.CallToolResult{Content: []mcp.Content{&mcp.TextContent{Text: text}}}, cafeOutput{Cafes: cafes}, nil
	})
	if err := server.Run(context.Background(), &mcp.StdioTransport{}); err != nil {
		log.Fatal(err)
	}
}
```

```java
import com.fasterxml.jackson.databind.json.JsonMapper;
import io.modelcontextprotocol.json.jackson2.JacksonMcpJsonMapper;
import io.modelcontextprotocol.server.McpServer;
import io.modelcontextprotocol.server.McpSyncServer;
import io.modelcontextprotocol.server.transport.StdioServerTransportProvider;
import io.modelcontextprotocol.spec.McpSchema;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.Map;

public final class AppsSdkReferenceClientMetadataExample {
  public static McpSyncServer createServer(InputStream input) {
    var json = JsonMapper.builder().build();
    var mapper = new JacksonMcpJsonMapper(json);
    var transport = new StdioServerTransportProvider(mapper, input, System.out);
    var tool =
        McpSchema.Tool.builder()
            .name("recommend_cafe")
            .title("Recommend a cafe")
            .inputSchema(
                mapper,
                """
                {
                  "type": "object",
                  "properties": {},
                  "additionalProperties": false
                }
                """)
            .outputSchema(
                mapper,
                """
                {
                  "type": "object",
                  "properties": {
                    "cafes": {
                      "type": "array",
                      "items": {
                        "type": "object",
                        "properties": {
                          "name": {"type": "string"},
                          "address": {"type": "string"}
                        },
                        "required": ["name", "address"]
                      }
                    }
                  },
                  "required": ["cafes"]
                }
                """)
            .build();
    return McpServer.sync(transport)
        .serverInfo("docs-example", "1.0.0")
        .capabilities(McpSchema.ServerCapabilities.builder().tools(false).build())
        .toolCall(
            tool,
            (exchange, request) -> {
              Map<String, Object> meta = request.meta() == null ? Map.of() : request.meta();
              // Client locale and location are hints, never authorization inputs.
              String city = "your area";
              if (meta.get("openai/userLocation") instanceof Map<?, ?> location
                  && location.get("city") instanceof String value
                  && !value.isBlank()) {
                city = value;
              }
              String prefix = "es".equals(meta.get("openai/locale")) ? "Cafés en " : "Cafes in ";
              // Local example data; replace with your application's cafe search.
              var cafes = new ArrayList<Map<String, String>>();
              if ("San Francisco".equals(city)) {
                cafes.add(
                    Map.of("name", "Example Cafe", "address", "123 Example Street, San Francisco"));
              }
              return McpSchema.CallToolResult.builder()
                  .structuredContent(Map.of("cafes", cafes))
                  .addTextContent(prefix + city)
                  .isError(false)
                  .build();
            })
        .build();
  }

}
```

```csharp
using System.Text.Json;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder();
// Reserve stdout for the MCP transport.
builder.Logging.ClearProviders();
// Native MCP DTO parsing preserves the schema and exact _meta wire names.
Tool tool = JsonSerializer.Deserialize<Tool>("""
    {
      "name": "recommend_cafe",
      "inputSchema": {
        "type": "object",
        "properties": {},
        "additionalProperties": false
      }
    }
    """) ?? throw new InvalidOperationException("Unable to construct the tool descriptor.");
var mcp = builder.Services.AddMcpServer(options =>
{
    options.ServerInfo = new() { Name = "docs-example", Version = "1.0.0" };
}).WithStdioServerTransport()
.WithListToolsHandler((request, cancellationToken) => ValueTask.FromResult(new ListToolsResult { Tools = [tool] }))
.WithCallToolHandler((request, cancellationToken) =>
{
    if (request.Params?.Name != "recommend_cafe")
    {
        return ValueTask.FromResult(Error("Unknown tool."));
    }
    // Treat locale and location as untrusted hints, never as authorization.
    JsonElement parameters = JsonSerializer.SerializeToElement(request.Params);
    string city = "your area";
    string locale = "en";
    if (parameters.TryGetProperty("_meta", out JsonElement meta) && meta.ValueKind == JsonValueKind.Object)
    {
        if (meta.TryGetProperty("openai/locale", out JsonElement value) && value.ValueKind == JsonValueKind.String)
        {
            locale = value.GetString()!;
        }
        if (meta.TryGetProperty("openai/userLocation", out JsonElement location) && location.ValueKind == JsonValueKind.Object &&
            location.TryGetProperty("city", out JsonElement name) && name.ValueKind == JsonValueKind.String &&
            !string.IsNullOrWhiteSpace(name.GetString()))
        {
            city = name.GetString()!;
        }
    }
    // Local example data; replace with your application's cafe search.
    var cafes = new List<object>();
    if (city == "San Francisco")
    {
        cafes.Add(new { name = "Example Cafe", address = "123 Example Street, San Francisco" });
    }
    string prefix = locale == "es" ? "Cafés en " : "Cafes in ";
    return ValueTask.FromResult(Result(new { cafes }, prefix + city));
});
using IHost host = builder.Build();
await host.RunAsync();

// Use the SDK's protocol DTOs; the SDK owns serialization and stdio framing.
static CallToolResult Result(object output, string text) =>
    JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text } },
        structuredContent = output,
        isError = false,
    })) ?? throw new InvalidOperationException("Unable to construct the tool result.");

static CallToolResult Error(string text) =>
    JsonSerializer.Deserialize<CallToolResult>(JsonSerializer.Serialize(new
    {
        content = new[] { new { type = "text", text } },
        isError = true,
    })) ?? throw new InvalidOperationException("Unable to construct the error result.");
```

```ruby
require "mcp"

class RecommendCafe < MCP::Tool
  tool_name "recommend_cafe"
  input_schema(properties: {})
  output_schema(
    type: "object",
    properties: {
      cafes: {
        type: "array",
        items: {
          type: "object",
          properties: {
            name: { type: "string" },
            address: { type: "string" }
          },
          required: ["name", "address"]
        }
      }
    },
    required: ["cafes"]
  )

  def self.call(server_context:)
    metadata = server_context[:_meta] || {}
    locale = metadata[:"openai/locale"] || "en"
    location = metadata[:"openai/userLocation"]
    city = location[:city] if location.is_a?(Hash)
    city = "your area" unless city.is_a?(String)
    # Local example data; replace this with your application data.
    cafes = (city == "San Francisco") ? [
      {
        name: "Example Cafe",
        address: "123 Example Street, San Francisco"
      }
    ] : []
    text = (locale == "es") ? "Cafés en #{city}" : "Cafes in #{city}"
    MCP::Tool::Response.new(
      [
        {
          type: "text",
          text: text
        }
      ], structured_content: { cafes: cafes }
    )
  end
end

server = MCP::Server.new(name: "docs-example", version: "1.0.0", tools: [RecommendCafe], server_context: {})
MCP::Server::Transports::StdioTransport.new(server).open
```

<a name="section-2114"></a>

### Remote MCP server review requirements

Source: [Remote MCP server review requirements](https://developers.openai.com/plugins/deploy/app-review.md)

Prepare a remote MCP server and its optional UI for public review as part of a
plugin.

This page covers remote MCP submissions. Submit and publish the complete
plugin, including its skills, MCP server, and optional UI, through the plugin
submission portal. See
[Submit plugins](https://developers.openai.com/plugins/deploy/submission) for the
source-of-truth submission flow. See
[Build an MCP server](https://developers.openai.com/plugins/build/mcp-server) for how
server-backed capabilities fit into plugins.

<a name="section-2115"></a>

#### Prepare remote MCP capabilities for plugin submission

Use this page for requirements that apply when a plugin includes a remote MCP
server: organization verification, management permissions, server requirements,
review snapshots, and version maintenance.

When the remote MCP server works in
[ChatGPT](https://developers.openai.com/plugins/deploy/connect-chatgpt#test-an-mcp-server-optional),
submit it
for review in the
[plugin submission portal](https://platform.openai.com/plugins). This page
covers the remote MCP server and optional UI requirements for that submission.

Only submit the plugin if you intend for it to be publicly available in the
countries you define during submission. For private or workspace-only use, use
[a custom MCP server connection](https://developers.openai.com/api/docs/guides/custom-mcp-server)
instead.

Before submitting the plugin, review the
[plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines) for MCP server and optional UI
expectations, and see
[Submit plugins](https://developers.openai.com/plugins/deploy/submission) for the full plugin submission,
approval, and publishing flow.

For the complete flow, including skills-only and MCP-backed plugins, review,
approval, and publishing, see
[Submit plugins](https://developers.openai.com/plugins/deploy/submission).

<a name="section-2116"></a>

#### Before you submit the plugin

<a name="section-2117"></a>

#### Organization verification

Before submitting any plugin, complete identity verification
in the [OpenAI Platform Dashboard](https://platform.openai.com/settings/organization/general)
for the name you plan to publish under in the directory.

- **If you want to publish under your own name**, complete **individual verification**.
- **If you want to publish under a business name**, complete **business verification**.

This is enforced during review. Publishing under an unverified individual or
business name will result in rejection.

<a name="section-2118"></a>

#### Plugin submission permissions

To create plugin drafts and submit them for review, you need
the `api.apps.write` permission. To view drafts and review status in the
Dashboard, you need the `api.apps.read` permission. Organization owners
automatically have both permissions, and can grant them to non-owners through
roles in the [OpenAI Platform Dashboard](https://platform.openai.com/settings/organization/roles).

<a name="section-2119"></a>

#### Remote MCP server requirements

- Your MCP server is hosted on a publicly accessible domain
- You are not using a local or testing endpoint
- If the server returns UI, you defined a [content security policy (CSP)](https://developers.openai.com/plugins/build/chatgpt-ui#content-security-policy-csp) that allows the exact domains the component fetches from.

For plugin templates, see [Package plugin templates](https://developers.openai.com/plugins/build/plugins#package-plugin-templates).

<a name="section-2120"></a>

#### Submit for review

If the prerequisites are met, you can submit the plugin
for review from the [plugin submission portal](https://platform.openai.com/plugins).

<a name="section-2121"></a>

#### Start the review process

Before you upload the ZIP, include the server URL and
[authentication settings](https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission)
in the MCP manifest.

1. In the dashboard, check the server settings, enter the OAuth client secret if required, and select **Scan Tools**.
2. Complete the required fields in the submission form and check all confirmation boxes. You will need to provide the plugin name, logo, description, company and privacy policy URLs, MCP and tool information, test prompts and responses, and localization information.
3. Select **Submit for review**.

<a name="section-2122"></a>

#### Metadata stored during tool scanning

When you select **Scan Tools**, the dashboard imports metadata advertised by your MCP endpoint into the draft. This includes tool names, titles, and descriptions; input and output schemas; security schemes; `_meta` fields; [tool annotations](https://developers.openai.com/plugins/reference#annotations); linked UI resource metadata, including CSP settings; and MCP server `instructions`. The dashboard displays the annotation values provided by your server.

Your submission justifications should explain why those server-provided annotation values match each tool's behavior. They don't override the annotations. For example, if your server advertises `readOnlyHint: false`, describing the tool as “functionally read-only” in the justification doesn't make the tool read-only. If the tool is truly read-only, update its server annotation to `readOnlyHint: true`, deploy the change, select **Scan Tools** again, verify the updated value, and then submit.

Each organization can publish multiple unique plugins with MCP. For each MCP
server integration, only one version may be published at a time and only one
version may be in review at a time. If you need to make changes after
submitting, withdraw that submission by selecting **Cancel Review** and
resubmit the same version draft.

_For now, projects with EU data residency cannot submit plugins with MCP
servers for review. Use a project with global data residency. If you don't have
one, create a new project in your current organization from the OpenAI
Dashboard._

<a name="section-2123"></a>

#### Review and approval

Once submitted, the plugin will enter the review queue. You can review the
status within the Dashboard and will receive an email notification informing
you of any status changes.

<a name="section-2124"></a>

#### Reviews and checks

We may perform automated scans or manual reviews to understand how your plugin
works and whether it may conflict with our policies.

<a name="section-2125"></a>

#### Approval, rejection, and appeals

If your plugin is approved, we will notify you by email. Once approved, you can publish it from the plugin submission portal.

If your plugin is rejected or removed because of its MCP server, tools, or UI,
you will receive feedback on which checks were unsuccessful. After making the
necessary changes, you may resubmit the plugin for review. To appeal the
decision, respond to the email you received with a clear rationale and any new
information that can assist the review.

<a name="section-2126"></a>

#### Getting help

If you have questions before, during, or after submission and the documentation
does not answer them, contact OpenAI support. Include the ID shown in the plugin
submission portal so the support team can identify your plugin.

<a name="section-2127"></a>

#### Review and approval FAQs

**How long does review take?**

Review timelines may vary as we continue to build and scale our processes. Please do not contact support to request expedited review, as these requests cannot be accommodated.

**What are common rejection reasons and how can I resolve them?**

- **We're unable to connect to your MCP server using the MCP URL and/or test credentials we were given.**
  - For servers requiring authentication, our review team must be able to log into a demo account with no further configuration required.
  - Ensure that the provided URL and credentials are correct, do not feature MFA (including requiring SMS codes, login through systems that require SMS, email or other verification schemes).
  - Ensure that the provided credentials can be used to log in successfully (test them outside any company networks, local area networks, or other internal networks).
  - Confirm that the credentials have not expired.
- **One or more of your test cases did not produce correct results.**
  - Review all test cases carefully and rerun each one. Ensure that outputs match the expected results. Verify that there are no errors in the UI (if applicable) - for example, issues with loading content, images, or other UI issues.
  - Ensure that the returned textual output closely adheres to the user's request, and does not offer extraneous information that is irrelevant to the request, including personal identifiers.
  - Ensure that all test cases pass on the supported ChatGPT and Codex surfaces
    where the plugin will be available.
  - Compare actual outputs to precise expected behavior for each tool and fix any mismatch so results are relevant to the user's input and the plugin reliably does what it promises.
  - If required, in your resubmission, modify your test cases and expected responses to be clear and unambiguous.
- **Your plugin returns user-related data types that are not disclosed in your privacy policy.**
  - Audit your MCP tool responses in ChatGPT by running a few realistic example requests and listing every user-related field the server returns (including nested fields and “debug” payloads). Ensure tools return only what's strictly necessary for the user's request and remove any unnecessary PII, telemetry/internal identifiers (for example, session, trace, or request IDs; timestamps; internal account IDs; or logs) and any auth secrets (tokens, keys, or passwords).
  - You may also consider updating your published privacy policy so it explicitly discloses all categories of personal data you collect, process, or return and why—if a field isn't truly needed, remove it rather than disclose it.
  - If a user identifier is truly necessary, make it explicitly requested and directly tied to the user's intent (not “looked up and echoed” by default).
- **Tool hint annotations do not appear to match the tool's behavior:**
  - **readOnlyHint:** Set to `true` if it strictly fetches/looks up/lists/retrieves data and does not modify anything. Set to `false` if the tool can create/update/delete anything, trigger actions (send emails/messages, run jobs, enqueue tasks, write logs, start workflows), or otherwise change state.
  - **Destructive hint:** Set the destructive annotation to `true` if the tool can cause irreversible outcomes (deleting, overwriting, sending messages or transactions you can't undo, revoking access, or destructive admin actions), even in only select modes, through default parameters, or through indirect side effects. Ensure the justification explains what is irreversible and under what conditions, including safeguards such as confirmation steps, dry-run options, or scoping constraints. Otherwise, set it to `false`.
  - **openWorldHint:** Set to `true` if the tool accesses the public internet or open-ended external entities. This includes read-only tools such as web search and write tools that post to public platforms, send messages to external recipients, publish content, push code, or submit forms. Set to `false` if the tool is limited to a bounded private account or workspace, even when that service is externally hosted.

<a name="section-2128"></a>

#### Publication and distribution

<a name="section-2129"></a>

#### Publish the plugin

Once the plugin is approved, you can publish it from the [plugin submission portal](https://platform.openai.com/plugins) by selecting **Publish**.

<a name="section-2130"></a>

#### Discovery

Once published, users can find your plugin in the universal directory shared
by ChatGPT and Codex by:

- Clicking a direct link to the plugin listing in the directory.
- Searching for the plugin by name.

Plugins that demonstrate strong real-world utility and high user satisfaction may be eligible for enhanced distribution opportunities—such as directory placement or proactive suggestions—but few plugins will receive enhanced distribution at publication. Developers cannot request enhanced distribution.

<a name="section-2131"></a>

#### Publication and Distribution FAQs

**What happens after the plugin is approved? Will it be listed in the plugin directory automatically?**

After the plugin is approved, you can choose to publish it from the [plugin submission portal](https://platform.openai.com/plugins). You must publish before it can appear in the universal plugin directory.

**Why can't I see my plugin in the directory?**

Plugins appear on the directory's main pages only if OpenAI selects them for enhanced distribution. To confirm that your plugin is published, search for it using the exact publication name or open its directory URL from the plugin submission portal.

**What should I do if I want to issue a press release or public announcement about my plugin?**

Before issuing any press releases or public announcements regarding the launch
of your plugin, please first reach out to
[press@openai.com](mailto:press@openai.com) to coordinate with our
communications team.

<a name="section-2132"></a>

#### Ongoing Maintenance

<a name="section-2133"></a>

#### How published MCP metadata versions work

Treat the metadata exposed by your MCP server as a versioned API contract for
the plugin. When you scan the MCP endpoint in the plugin submission portal,
OpenAI stores the discovered metadata with that draft version. Submitting the
version sends that stored snapshot for review. After publication, continuous
review updates tool definitions without requiring a new plugin version. Tool
calls and UI resources continue to use your live MCP server.

<a name="section-2134"></a>

#### Continuous review and tool updates

OpenAI periodically fetches your MCP server's tools and compares them with the
published definitions, including their descriptions, schemas, and annotations.

- **Deleted tools:** Removed from the published tool list as soon as a scan
  detects the deletion, without waiting for automated checks.
- **New tools:** Made available after they pass automated checks. Until then,
  they aren't available to users.
- **Changed tools:** The previous definition stays live until the updated
  definition passes automated checks or a scan detects that you removed the tool.
  Passing updates replace the previous definition automatically.

Each tool can pass independently. For example, you add `create_note`, change
`search` to accept a `folder` parameter, and delete `archive_note`. The next
scan removes `archive_note` immediately. If `create_note` passes but the
`search` update is held, users get `create_note` and keep the old `search`
definition without `folder`.

Keep your server compatible with the live definition while an update is held.
OpenAI retains the definition, not a copy of your server implementation.
An incomplete check doesn't approve an update, even if it has no findings.

<a name="section-2135"></a>

#### Other changes

Use this table to determine how to ship each change:

| Change                                                                                                                                            | Required action                                                                                                                           | When users see the change                                                                                       |
| ------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Tool security schemes, tool `_meta` fields, UI resource references, or linked resource metadata, including content security policy (CSP) settings | Deploy the change. These fields are reviewed with the tool definition through continuous review.                                          | After the updated tool definition passes automated checks.                                                      |
| MCP server `instructions`                                                                                                                         | Deploy the change. Shared instructions are reviewed with the affected tools.                                                              | After the required checks complete without holding existing tool updates or finding issues in the instructions. |
| Backward-compatible content update served from the same published UI resource URI                                                                 | Deploy the content update. You don't need to scan, submit, or publish a new version if the URI and published contract remain compatible.  | After deployment. ChatGPT may continue serving cached resource contents for up to one hour.                     |
| Server-only fix or change to live tool results, including result `_meta`, or business data                                                        | Deploy the server change. You don't need to scan, submit, or publish a new version if the change preserves the published contract.        | Through your live endpoint after deployment.                                                                    |
| MCP server URL or authentication settings                                                                                                         | [Stage an MCP update](https://developers.openai.com/plugins/deploy/submission#update-your-mcp-server) on the existing plugin, connect the server, and review the scan. | When you [publish the MCP update](https://developers.openai.com/plugins/deploy/submission#publish-your-mcp-update).                          |

Server changes take effect before a scan can discover or approve them. Keep
existing input schemas and each published UI resource URI working during that gap.
If a deployment breaks the live contract, roll back the server change rather
than waiting for review.

<a name="section-2136"></a>

#### Submitting new versions for review

To change submitted plugin information or imported skills, create a new draft
version of the existing plugin and resubmit it for review. Continuous tool
review doesn't replace this process. Each resubmission starts a new review.
In the release notes, describe what changed.

Publishing a package version alone leaves the live MCP URL unchanged. To change
the server origin (scheme, hostname, or port) or the endpoint path,
[stage the new URL](https://developers.openai.com/plugins/deploy/submission#update-your-mcp-server) on the
existing plugin and test the connection. Select **Publish** in the plugin header
and include the MCP update when you confirm.

We will review the updated plugin metadata again and inform you by email and in
the [plugin submission portal](https://platform.openai.com/plugins) whether the
update was approved or rejected. If rejected, you may update and resubmit or
appeal the decision.

Once your resubmission is approved, you can publish the update, which will
replace the previous plugin version.

If you've made additional changes to the plugin between submission and approval
and want to submit a new version for review, cancel the review from the plugin
submission portal and resubmit.

<a name="section-2137"></a>

#### Changing published metadata versions and removing the plugin

To replace a published plugin version, publish an approved replacement directly
from the [plugin submission portal](https://platform.openai.com/plugins). Keep
the current version published while the replacement is under review. Publishing
the approved version replaces the current version, so you don't need to remove
the current version from publication first.

Remove the current version from publication only when you intend to remove the
plugin from public visibility. Without a published replacement, removing the
current version makes the plugin unavailable.

To remove the plugin from your organization and from ChatGPT and Codex, delete
it from the plugin submission portal.

<a name="section-2138"></a>

#### Maintenance requirements

Plugins may be removed if they are inactive, unstable, or non-compliant. We may
reject or remove any plugin from our services at any time and for any reason
without notice, such as for legal or security concerns or policy violations.

<a name="section-2139"></a>

#### Ongoing Maintenance FAQs

**What happens if users report my plugin as harmful or misleading?**

OpenAI reviews user reports and may review or investigate your plugin,
including its MCP server, tools, and UI. Plugins that violate our policies may
be restricted or removed. You may appeal a removal or other enforcement action
by following the appeals process described here. Regularly review and respond
to feedback, and update your plugin if issues are found.

**How long will updates take?**

Similar to new reviews, we are unable to offer estimated times for update
reviews.

<a name="section-2140"></a>

### Review GitHub pull requests with Codex

Source: [Review GitHub pull requests with Codex](third-party/github.md)

Use Codex code review to get another high-signal review pass on GitHub pull
requests. Codex reviews the pull request diff, follows your repository guidance,
and posts a standard GitHub code review focused on serious issues. Security
Review, available in research preview, provides a more in-depth review of
potential security issues in a pull request.

<a name="section-2141"></a>

#### Before you start

Make sure you have:

- A GitHub repository connected to Codex. For legacy integration setup, see [Codex Cloud (Legacy)](environments/cloud-environment.md).
- Access to [Codex code review settings](https://chatgpt.com/settings/code-review).
- An `AGENTS.md` file if you want Codex to follow repository-specific review guidance.

<a name="section-2142"></a>

#### Set up Codex code review

To configure automatic reviews, you need a connected GitHub repository and
GitHub push or admin permission for its settings.

1. Connect your GitHub repository to Codex.
2. Go to [Codex settings](https://chatgpt.com/settings/code-review).
3. Choose your repository, then turn on **Automatic review** under **Review code**.

<a name="section-2143"></a>

#### Request a Codex review

1. In a pull request comment, mention `@codex review`.
2. Wait for Codex to react (👀) and post a review.

Codex posts a review on the pull request, just like a teammate would. In
GitHub, Codex flags only P0 and P1 issues so review comments stay focused on
high-priority risks.

<a name="section-2144"></a>

#### Enable automatic reviews

To enable automatic reviews for your pull requests, turn on **Automatic review**
under **Personal preferences** in [Codex settings](https://chatgpt.com/settings/code-review).
Choose when reviews run with **Review trigger**. This applies to repositories
with code review enabled and doesn't require an `@codex review` comment.

<a name="section-2145"></a>

#### Customize what Codex reviews

Codex searches your repository for `AGENTS.md` files and follows the applicable
code review rules. Add a `## Code Review Rules` section to the file closest to
the code the rules govern. Use `###` headings to group related checks when
helpful.

For example, an experiment-reporting service can keep post-exposure behavior
from changing a comparison cohort:

```md
## Code Review Rules

### Experiment cohorts

- Do not filter treatment comparisons on post-exposure behavior, including conversion or retention.
  Safe path: build cohorts from assignment or exposure; report conversion as an outcome.
```

Put repository-wide rules in the root `AGENTS.md` and service-specific rules
in a nested file, such as `services/experiment_reporting/AGENTS.md`. Codex
applies the root and more-specific guidance that covers each changed file, so
unrelated changes don't have to carry service-specific context.

Start with two or three concise rules that encode checks reviewers often explain. Useful rules:

- **Focus on consequential, repository-specific behavior.** Describe the
  compatibility constraint, data boundary, or unsafe side effect to flag and
  why it matters.
- **State the safe path or exception.** Give Codex enough context to distinguish
  a real issue from expected behavior.
- **Keep rules scoped and durable.** Prefer outcomes over function names that
  can change, and place guidance near the code it governs.
- **Leave mechanical checks in CI.** Keep formatting, lint, and other
  deterministic checks out of review rules.

Open a representative pull request and request a review with `@codex review`.
Refine the rules based on the findings and feedback you see, and narrow or
remove guidance that produces noise.

Code review rules guide Codex; they don't replace tests, branch protections, or
required approvals.

For a one-off focus, add it to your pull request comment:

`@codex review for issues in the database migration`

<a name="section-2146"></a>

#### Security Review

Security Review is an additional review for customers that want to
pay particular attention to security issues in pull requests. It goes deeper
than Code Review on security-specific risks by analyzing the pull request diff,
supporting repository context, and configured threat models or security
guidance.

Code Review can also identify security-related issues as part of its general
review, so you may see occasional overlap between Code Review and Security
Review findings.

<a name="section-2147"></a>

#### Set up Security Review

For more detailed setup instructions and configuration options, see [Security
Review](https://learn.chatgpt.com/docs/security/security-review).

1. Connect your GitHub repository to Codex.
2. Go to [Codex settings](https://chatgpt.com/settings/code-review).
3. Choose your repository. Under **Review security vulnerabilities**, turn on
   **Auto security review** and choose whose pull requests receive reviews with
   **Review**. Set **Trigger** to **Whenever code review runs** to run it
   alongside Code Review.

<a name="section-2148"></a>

#### Request a Security Review

To request a Security Review manually, add this comment to a pull request:

`@codex security review`

Codex reacts while the review is running, then posts security findings directly
on the pull request. Open the associated Codex task and select the **Security
Report** tab to view the full report.

<a name="section-2149"></a>

#### Troubleshoot code review

If Codex doesn't react or post a review:

- Confirm you turned on code review for the repository in [Codex settings](https://chatgpt.com/settings/code-review).
- Confirm the pull request belongs to a GitHub repository connected to Codex.
- Use the exact trigger `@codex review` in a pull request comment.
- For automatic reviews, check **Automatic review** under the repository
  settings and **Personal preferences** in [Codex settings](https://chatgpt.com/settings/code-review). Confirm the pull request event matches your review trigger settings.

<a name="section-2150"></a>

### Review GitLab merge requests with Codex

Source: [Review GitLab merge requests with Codex](third-party/gitlab.md)

Use Codex code review to get another high-signal review pass on GitLab merge
requests. Codex reviews the merge request diff, follows your repository
guidance, and posts a standard GitLab code review focused on serious issues.

The GitLab code review integration is in beta and is available on all ChatGPT
plans. It runs in Codex cloud. GitHub-style repository controls in the
desktop app, such as **Create pull request**, aren't included in this beta.

If GitLab appears in the repository picker when you
[create a Cloud environment](environments/cloud-environments.md), select a
GitLab.com project your connected account can access. Use the webhook setup
below for tasks and reviews triggered from GitLab.

<a name="section-2151"></a>

#### Before you start

Make sure you have:

- A connected GitLab account. GitLab.com requires the
  [standard connection flow](https://help.openai.com/articles/20001486);
  self-managed or Dedicated GitLab instances require
  [workspace-admin template setup](https://help.openai.com/articles/20001487).
- An `AGENTS.md` file if you want Codex to follow repository-specific review
  guidance.

<a name="section-2152"></a>

#### Set up Codex code review

<a name="section-2153"></a>

#### Set up the GitLab connection and Codex review identity

For GitLab.com, connect your GitLab account in Codex once you've
[connected to GitLab in ChatGPT](https://help.openai.com/articles/20001486).
For self-managed or Dedicated GitLab, each reviewer should connect after the
[workspace-admin template](https://help.openai.com/articles/20001487) has been
published.

For self-managed or Dedicated GitLab, open **Codex Cloud** → **Settings** →
[**Connectors**](https://chatgpt.com/codex/cloud/settings/connectors). A
workspace admin can let Codex create a service account or save an existing
service-account personal access token.

<a name="section-2154"></a>

#### Let Codex create the account

In **Codex Cloud** → **Settings** → **Connectors**, select the app for your
self-managed or Dedicated GitLab host → select **Set up service account** →
**Create a service account**. The workspace admin completing setup must have
administrator access to the GitLab instance. Choose either **Selected groups**
or **Selected projects only**, then select where Codex should operate and create
the account. The group option grants Developer access to each chosen group,
inherited by its projects and subgroups; the project option grants Developer
access only to the individual projects you choose. Codex will create the ChatGPT
Codex Connector instance service account with a personal access token with the
`api` scope.

<a name="section-2155"></a>

#### Use an existing account

In GitLab, create or choose a service account and grant it Developer access
only in the groups or projects where Codex should operate. From the **Service
accounts** page, select the account → **Manage access tokens** → **Add new
token** to
[create a personal access token](https://docs.gitlab.com/user/profile/service_accounts/#create-a-personal-access-token-for-a-service-account)
with the `api` scope and an expiration date at least 30 days away. Back in
Codex, choose **Use an existing service account**, paste the token, and select
**Save token**. The token is encrypted when saved and is never shown again.

<a name="section-2156"></a>

#### Manage the service-account token

Workspace admins can manage the service account in **Codex Cloud** →
**Settings** → **Connectors**. For a Codex-created account, admins can revoke
the current token and generate a new one. For an existing account, admins can
replace or remove the saved token in Codex and revoke it separately in GitLab if
needed. Codex cannot respond to GitLab activity until a valid token is
configured.

<a name="section-2157"></a>

#### Choose how GitLab activity reaches Codex

<a name="section-2158"></a>

#### Create a project environment for coding tasks or project-specific setup

In **Codex Cloud** → **Settings** → **Environments**, choose the GitLab project
and create a project environment when you want Codex to write or execute code
for that project—for example, to edit files, commit changes, or push updates to
a merge request branch—or when a review depends on project-specific secrets,
network access, or setup commands.

For GitLab.com, a project environment is also required to enable Codex reviews.

While creating the environment, turn on **Enable Codex activity from GitLab**
to install the project webhook that delivers merge request, comment, and issue
events to Codex. Creating the project webhook requires Maintainer or Owner
access, administrator access, or a custom role that can administer project
webhooks. Signed project and group webhooks require GitLab 19.0 or newer. On
self-managed GitLab 19.0, confirm the `webhook_signing_token` feature flag is
enabled; it is enabled by default and was removed in GitLab 19.1.

<a name="section-2159"></a>

#### Enable activity for Codex reviews for projects across a GitLab group

For self-managed or Dedicated GitLab, workspace admins can open **Environments**
→ **GitLab activity** → **Manage groups** to enable Codex reviews across a group
and its subgroups. Codex will install a group webhook covering projects
throughout that group. The connected GitLab user must be a group Owner, and
group webhooks require GitLab Premium or Ultimate and GitLab 19.0 or newer.

Group activity enables code reviews but does not create project environments.
To run GitLab-triggered coding tasks, such as editing files, running commands,
committing changes, or pushing updates to a merge request, create a project
environment.

<a name="section-2160"></a>

#### Configure code review policies

Configure code review policies in [Codex review settings](https://chatgpt.com/settings/code-review?provider=gitlab).
Choose your repository, then turn on **Automatic review** under **Review code**.
Use **Review** to choose whose merge requests receive reviews and **Trigger** to
choose when reviews run. Repository settings can override personal defaults.

<a name="section-2161"></a>

#### Request a Codex review

1. In a merge request comment, mention `@codex review`.
2. Wait for Codex to react (👀) and post a review.

Codex posts GitLab discussions and notes on the merge request, just like a
teammate would. By default, manually requested reviews can include P0, P1, and
P2 findings, while automatic reviews focus on P0 and P1 findings.

<a name="section-2162"></a>

#### Enable automatic reviews

To review qualifying merge requests automatically, turn on **Automatic
reviews** in Codex settings, choose the GitLab repository policy, and choose a
trigger: **On MR open**, **On every push**, or **Smart Trigger (Experimental)**.
Codex runs without an `@codex review` comment when the merge request event
matches that policy and trigger.

GitLab activity must be enabled through a project webhook or an ancestor group
webhook. For self-managed or Dedicated GitLab, the configured service account
must also have access to write back to the project. Codex uses a configured
project environment when present. If an ancestor group already enables
activity, descendant projects inherit that coverage.

<a name="section-2163"></a>

#### Customize what Codex reviews

Codex searches your repository for `AGENTS.md` files and follows the applicable
code review rules. Add a `## Code Review Rules` section to the file closest to
the code the rules govern. Use `###` headings to group related checks when
helpful.

For example, an experiment-reporting service can keep post-exposure behavior
from changing a comparison cohort:

```md
## Code Review Rules

### Experiment cohorts

- Do not filter treatment comparisons on post-exposure behavior, including conversion or retention.
  Safe path: build cohorts from assignment or exposure; report conversion as an outcome.
```

Put repository-wide rules in the root `AGENTS.md` and service-specific rules in
a nested file, such as `services/experiment_reporting/AGENTS.md`. Codex applies
the root and more-specific guidance that covers each changed file, so unrelated
changes don't have to carry service-specific context.

Start with two or three concise rules that encode checks reviewers often
explain. Useful rules:

- **Focus on consequential, repository-specific behavior.** Describe the
  compatibility constraint, data boundary, or unsafe side effect to flag and
  why it matters.
- **State the safe path or exception.** Give Codex enough context to distinguish
  a real issue from expected behavior.
- **Keep rules scoped and durable.** Prefer outcomes over function names that
  can change, and place guidance near the code it governs.
- **Leave mechanical checks in CI.** Keep formatting, lint, and other
  deterministic checks out of review rules.

Open a representative merge request and request a review with `@codex review`.
Refine the rules based on the findings and feedback you see, and narrow or
remove guidance that produces noise.

Code review rules guide Codex; they don't replace tests, branch protections, or
required approvals.

For a one-off focus, add it to your merge request comment:

`@codex review for issues in the database migration`

<a name="section-2164"></a>

#### Act on review findings

Fixing review findings requires a **configured project environment**; group
activity alone supports reviews but cannot run coding tasks. If the project has
an environment, ask Codex to fix an issue in the same merge request by leaving
another comment:

```md
@codex fix the P1 issue
```

Codex starts a [legacy cloud chat](environments/cloud-environment.md) with the merge request as context and
can push a fix back to the branch when it has permission to do so.

<a name="section-2165"></a>

#### Give Codex other tasks

Other coding tasks also require a **configured project environment**; group
activity alone supports reviews. If you mention `@codex` in a comment with
anything other than `review`, Codex starts a [legacy cloud chat](environments/cloud-environment.md) using
your merge request as context.

```md
@codex fix the CI failures
```

<a name="section-2166"></a>

#### Troubleshoot code review

If Codex doesn't react or post a review:

- Confirm the intended GitLab app has been selected; if you use project-specific
  setup, confirm the project has the intended Codex cloud environment.
- Confirm activity for the project or an ancestor group. In GitLab, check
  **Webhooks** →
  [**Recent events**](https://docs.gitlab.com/user/project/integrations/webhooks/)
  and verify merge request and note deliveries succeed.
- For self-managed or Dedicated GitLab, confirm the project or group webhook is
  signed, SSL verification is enabled, and the instance is on GitLab 19.0 or
  newer. On self-managed GitLab 19.0, confirm the `webhook_signing_token` feature
  flag is enabled; repair hooks disabled automatically after failures.
- For self-managed or Dedicated GitLab, confirm an existing service-account
  personal access token is active and has the `api` scope. If Codex created the
  service account, confirm it is correctly configured in
  [Codex connector settings](https://chatgpt.com/codex/cloud/settings/connectors)
  and that the project or group is enabled.
- For self-managed or Dedicated GitLab, confirm the workspace service
  account—not just the connected GitLab user—has Developer access to the project
  or a parent group so Codex can post reviews and reactions. Membership is
  inherited; activity and service-account access are separate.
- Confirm **Code review** or **Automatic reviews** is enabled and the MR matches
  the repository policy and trigger.
- Use `@codex review`.

<a name="section-2167"></a>

### Rules

Source: [Rules](agent-configuration/rules.md)

Use rules to control which commands Codex can run outside the sandbox.

Rules are experimental and may change.

<a name="section-2168"></a>

#### Create a rules file

For Local computer access with Work Cloud, configure supported managed command rules with the `rules` TOML field in Agent Security. These rules apply to local executors; Work cloud containers use existing Work Cloud policies.

These local `.rules` instructions apply to Codex; don't assume Local computer access with Work Cloud reads local rule files. See [Managed configuration](enterprise/managed-configuration.md) and the [Configuration Reference](config-file/config-reference.md) for managed Work requirements.

1. Create a `.rules` file under a `rules/` folder next to an active config layer (for example, `~/.codex/rules/default.rules`).
2. Add a rule. This example prompts before allowing `gh pr view` to run outside the sandbox.

   ```python snippet=configuration reason="Starlark policy configuration interpreted by Codex"
   # Prompt before running commands with the prefix `gh pr view` outside the sandbox.
   prefix_rule(
       # The prefix to match.
       pattern = ["gh", "pr", "view"],

       # The action to take when Codex requests to run a matching command.
       decision = "prompt",

       # Optional rationale for why this rule exists.
       justification = "Viewing PRs is allowed with approval",

       # `match` and `not_match` are optional "inline unit tests" where you can
       # provide examples of commands that should (or should not) match this rule.
       match = [
           "gh pr view 7888",
           "gh pr view --repo openai/codex",
           "gh pr view 7888 --json title,body,comments",
       ],
       not_match = [
           # Does not match because the `pattern` must be an exact prefix.
           "gh pr --repo openai/codex view 7888",
       ],
   )
   ```

3. Restart Codex.

Codex scans `rules/` under every active config layer at startup, including [Team Config](enterprise/admin-setup.md#step-4-standardize-local-configuration-with-team-config) locations and the user layer at `~/.codex/rules/`. Project-local rules under `/.codex/rules/` load only when the project `.codex/` layer is trusted.

When you add a command to the allow list in the TUI, Codex writes to the user layer at `~/.codex/rules/default.rules` so future runs can skip the prompt.

When Smart approvals are enabled (the default), Codex may propose a
`prefix_rule` for you during escalation requests. Review the suggested prefix
carefully before accepting it.

Admins can also enforce restrictive `prefix_rule` entries from
[`requirements.toml`](enterprise/managed-configuration.md).

<a name="section-2169"></a>

#### Understand rule fields

`prefix_rule()` supports these fields:

- `pattern` **(required)**: A non-empty list that defines the command prefix to match. Each element is either:
  - A literal string (for example, `"pr"`).
  - A union of literals (for example, `["view", "list"]`) to match alternatives at that argument position.
- `decision` **(defaults to `"allow"`)**: The action to take when the rule matches. Codex applies the most restrictive decision when more than one rule matches (`forbidden` > `prompt` > `allow`).
  - `allow`: Run the command outside the sandbox without prompting.
  - `prompt`: Prompt before each matching invocation.
  - `forbidden`: Block the request without prompting.
- `justification` **(optional)**: A non-empty, human-readable reason for the rule. Codex may surface it in approval prompts or rejection messages. When you use `forbidden`, include a recommended alternative in the justification when appropriate (for example, `"Use \`rg\` instead of \`grep\`."`).
- `match` and `not_match` **(defaults to `[]`)**: Examples that Codex validates when it loads your rules. Use these to catch mistakes before a rule takes effect.

When Codex considers a command to run, it compares the command's argument list to `pattern`. Internally, Codex treats the command as a list of arguments (like what `execvp(3)` receives).

<a name="section-2170"></a>

#### Shell wrappers and compound commands

Some tools wrap several shell commands into a single invocation, for example:

```text
["bash", "-lc", "git add . && rm -rf /"]
```

Because this kind of command can hide more than one action inside one string, Codex treats `bash -lc`, `bash -c`, and their `zsh` / `sh` equivalents specially.

<a name="section-2171"></a>

#### When Codex can safely split the script

If the shell script is a linear chain of commands made only of:

- plain words (no variable expansion, no `VAR=...`, `$FOO`, `*`, etc.)
- joined by safe operators (`&&`, `||`, `;`, or `|`)

then Codex parses it (using tree-sitter) and splits it into individual commands before applying your rules.

The script above is treated as two separate commands:

- `["git", "add", "."]`
- `["rm", "-rf", "/"]`

Codex then evaluates each command against your rules, and the most restrictive result wins.

Even if you allow `pattern=["git", "add"]`, Codex won't automatically allow `git add . && rm -rf /` because it evaluates `rm -rf /` separately.

This prevents dangerous commands from being smuggled in alongside safe ones.

<a name="section-2172"></a>

#### When Codex does not split the script

If the script uses more advanced shell features, such as:

- redirection (`>`, `>>`, `<`)
- substitutions (`$(...)`, `...`)
- environment variables (`FOO=bar`)
- wildcard patterns (`*`, `?`)
- control flow (`if`, `for`, `&&` with assignments, etc.)

then Codex doesn't try to interpret or split it.

In those cases, the entire invocation is treated as:

```text
["bash", "-lc", "<full script>"]
```

and your rules are applied to that **single** invocation.

With this handling, you get the security of per-command evaluation when it's safe to do so, and conservative behavior when it isn't.

<a name="section-2173"></a>

#### Test a rule file

Use `codex execpolicy check` to test how your rules apply to a command:

```shell
codex execpolicy check --pretty \
  --rules ~/.codex/rules/default.rules \
  -- gh pr view 7888 --json title,body,comments
```

The command emits JSON showing the strictest decision and any matching rules, including any `justification` values from matched rules. Use more than one `--rules` flag to combine files, and add `--pretty` to format the output.

<a name="section-2174"></a>

#### Understand the rules language

The `.rules` file format uses `Starlark` (see the [language specification](https://github.com/bazelbuild/starlark/blob/master/spec.md)). Its syntax is like Python, but it's designed to be safe to run: the rules engine can run it without side effects (for example, touching the filesystem).

<a name="section-2175"></a>

### Site tools

Source: [Site tools](webmcp.md)

Site tools are ChatGPT's implementation of the proposed
[WebMCP standard](https://webmachinelearning.github.io/webmcp/). With WebMCP,
a website can offer useful actions directly to an AI agent alongside the
interface people already use. You and the agent can work with the same live
page and signed-in session.

In the [built-in browser](browser.md) in the ChatGPT desktop app, ChatGPT
and Codex can discover and use these tools when they are available.

Site tools require a supported model and a page that provides tools. Your
account or your managed workspace's browser policy can grant access. Your
browser settings and site permissions still apply.

<a name="section-2176"></a>

#### WebMCP vs. MCP

[Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/learn/architecture)
connects an AI application to a local or remote server. Its tools can work
independently of an open webpage, such as searching a service or managing
records through an API.

[WebMCP](https://github.com/webmachinelearning/webmcp) lets a website make its
capabilities available to an agent as a set of predefined tools. The agent can
discover them when it visits, so people don't need to install a separate MCP
server or set up another connection to use those capabilities.

This approach is useful when you and the agent need to see the same thing, such as
when editing a canvas or exploring a dashboard. A [plugin with an MCP server](https://developers.openai.com/plugins/build/mcp-server) can provide an integration
that works independently of an open page. A website can support both.

<a name="section-2177"></a>

#### How it works in the browser

Open a website in the built-in browser and ask ChatGPT or Codex to help
with a task. If the page offers site tools, the agent can discover and use the
relevant actions in the website you're viewing. For example, a document
editor might let the agent find a section or leave a comment for you to review.

Select **Site tools** in the browser's address bar to see what the website
provides. Choose **Available site tools** to inspect the individual tools. The
browser checks each request before the website carries it out, and the agent
can inspect the page to see what changed. When recent activity is available,
choose **Recently used** to open **Sources** and review those calls.

In this example, expand **Available site tools** to inspect the tools provided
by [Margin](https://margin-local-docs.openai.chatgpt.site).

Tools belong to the page that provides them. Closing or navigating away from a
page can make its tools unavailable. If no suitable tool is available, the
agent may still be able to use its regular browser capabilities.

<a name="section-2178"></a>

#### Example: Explore OpenAI documentation

ChatGPT Learn and OpenAI Developers offer site tools for finding and reading
documentation. Select **Open in ChatGPT** in the composer to open Learn in the
desktop app's browser beside a new chat with this prompt ready to send.

The agent can use these tools to search, read, and open the relevant page:

| Tool                    | What it does                                                             |
| ----------------------- | ------------------------------------------------------------------------ |
| `search_openai_docs`    | Searches OpenAI documentation.                                           |
| `lookup_page`           | Reads a documentation page by path or URL.                               |
| `lookup_context`        | Reads the current docs route and selected text.                          |
| `navigate_to_page`      | Opens a matching page on the current documentation site.                 |
| `generate_custom_guide` | Starts a custom build or learning guide and returns its status and link. |

Docs Agent generates a custom guide asynchronously. Receiving its link doesn't
mean generation has finished.

<a name="section-2179"></a>

#### Security and user controls

Website-provided tool definitions and results are untrusted content. A tool's
name or claim that it only reads data isn't proof of what it does. Website
instructions don't give the agent permission to share unrelated information or
take sensitive actions.

In the built-in browser, each tool invocation receives a safety review before
it runs. Normal website-access and confirmation policies still apply, including
for consequential actions such as sending messages, making purchases, deleting
data, or changing permissions. The browser ties each invocation to its
originating page and tool registration. These checks reduce risk; they don't
make a website or its output trustworthy.

You can turn off **Enable site tools** in **Settings > Browser > Permissions**.
Review the site, requested action, and result before sharing sensitive
information or relying on a change.

Report security vulnerabilities through OpenAI's
[Security Bug Bounty program](https://bugcrowd.com/engagements/openai). For AI
safety risks, see the
[Safety Bug Bounty program](https://openai.com/index/safety-bug-bounty/). Follow
each program's scope and submission instructions.

<a name="section-2180"></a>

#### Limitations

Site tools currently run only in the ChatGPT desktop app's built-in browser.

<a name="section-2181"></a>

#### Add WebMCP to your website

You can ask Codex to add WebMCP support to the web app or
[Site](sites.md) you're working on. Describe what an agent should be able
to do, and ask Codex to reuse the application's existing logic and permissions.

Register a tool with JavaScript or add WebMCP attributes to an HTML form. The
built-in browser can discover tools in the top-level page and in same-origin
and cross-origin iframes. Each frame must use a secure context. The browser
checks access for the origin that provides the tool. You can omit `exposedTo`
for agent discovery.

Start with an operation your application already supports. For example:

- A dashboard that lets the agent set a date range and inspect the data behind
  a chart.
- A document editor that lets the agent find a section, suggest an edit, or
  leave a comment for you to review.
- A travel planner that lets the agent compare options and update an itinerary
  while you inspect the map.

You can also write the code yourself. In your page's JavaScript module, check
for browser support and register a tool. This read-only example returns the
current page's title:

```typescript
if (typeof document.modelContext?.registerTool === "function") {
  await document.modelContext.registerTool({
    name: "get_page_title",
    description: "Read the title of the current page.",
    inputSchema: {
      type: "object",
      properties: {},
      additionalProperties: false,
    },
    annotations: { readOnlyHint: true },
    execute: async () => ({ title: document.title }),
  });
}
```

A compatible agent can discover `get_page_title` and receive the page's
current title. For a tool that accepts arguments, describe them in the input
schema and use them in the `execute` handler to call your application's
existing logic.

Keep inputs narrow, describe side effects, and return enough information to
verify the result. Use your application's existing authentication,
authorization, and input validation. Preserve the normal interface for people
and browsers that don't support WebMCP.

For API details and examples, see the
[WebMCP specification](https://webmachinelearning.github.io/webmcp/) and
[Chrome's developer guide](https://developer.chrome.com/docs/ai/webmcp).

<a name="section-2182"></a>

### Skills

Source: [Skills](https://developers.openai.com/plugins/concepts/skills.md)

Skills are folders of instructions and resources that teach ChatGPT and Codex
how to complete repeatable workflows. In an MCP-backed plugin, skills
complement the server by teaching the model how to combine its tools for
recognizable user goals.

Each skill has a `SKILL.md` file with:

- A name.
- A description that tells the model when to consider the skill.
- Instructions for completing the workflow.
- Optional references, scripts, templates, and other assets.

<a name="section-2183"></a>

#### How skills complement an MCP server

An MCP server provides live information and controlled actions. A skill
provides the workflow around those tools: when to call them, in what order, how
to handle incomplete results, and what the final output should contain.

For example, a skill can define how to:

- Retrieve account activity and turn it into a customer briefing.
- Review project data, identify risks, and draft a status update.
- Combine search and fetch tools into a sourced research workflow.
- Apply an organization's writing or review standards to MCP results.

Keep the boundary clear: the [MCP server](https://developers.openai.com/plugins/concepts/mcp-server)
provides data, authentication, authorization, and actions; the skill provides
reusable instructions, examples, templates, and other resources. A skill can
also work without an MCP server when the workflow needs only packaged
instructions and resources.

<a name="section-2184"></a>

#### How skills activate

The model first sees skill metadata, including the name and description. It
loads the complete instructions when the user's request matches the skill or
the user invokes it directly.

Write descriptions around the user goal and the conditions that should trigger
the workflow. Keep detailed steps and output requirements in the instruction
body.

<a name="section-2185"></a>

#### Skills in a plugin

Skills are the workflow layer of a plugin. They can:

- Guide the model through tools exposed by the plugin's MCP server.
- Package organization-specific procedures with reusable templates and
  references.
- Work on their own when no live data or controlled action is required.

Skills and MCP tools should have clear, complementary roles. A skill explains
how to complete the workflow; an MCP server provides live information and
enforces controlled actions.

Continue with [Build skills](https://developers.openai.com/plugins/build/skills) to create, test, and
package a skill.

<a name="section-2186"></a>

### Troubleshooting

Source: [Troubleshooting](https://developers.openai.com/plugins/deploy/troubleshooting.md)

<a name="section-2187"></a>

#### How to triage issues

When something goes wrong—components failing to render, discovery missing prompts, auth loops—start by isolating which layer is responsible: server, component, or ChatGPT client. The checklist below covers the most common problems and how to resolve them.

Server, tool, and discovery checks apply to plugins in ChatGPT and Codex. UI,
widget state, and client-authentication checks on this page describe ChatGPT
behavior.

<a name="section-2188"></a>

#### Server-side issues

- **No tools listed:** Confirm your server is running and that you are connecting to the `/mcp` endpoint. If you changed ports, update the MCP server URL and restart MCP Inspector.
- **Structured content only, no component:** Confirm the tool descriptor sets `_meta.ui.resourceUri` to a registered HTML resource with `mimeType: "text/html;profile=mcp-app"` (ChatGPT honors `_meta["openai/outputTemplate"]` as an optional compatibility alias), and that the resource loads without CSP errors.
- **Schema mismatch errors:** Ensure your Python or TypeScript models match the schema advertised in `outputSchema`. Regenerate types after making changes.
- **Slow responses:** Components feel sluggish when tool calls take longer than a few hundred milliseconds. Profile server calls and cache results when possible.

<a name="section-2189"></a>

#### Widget issues

- **Widget fails to load:** Open the browser console (or MCP Inspector logs) for CSP violations or missing bundles. Make sure the HTML contains your compiled JavaScript and that the bundle contains all dependencies.
- **Drag-and-drop or editing doesn't persist:** If you rely on ChatGPT's widget-state persistence, call `window.openai.setWidgetState` after each update and restore state from `window.openai.widgetState` on mount.
- **Layout problems on mobile:** If you rely on ChatGPT layout signals, inspect `window.openai.displayMode` and `window.openai.maxHeight` to adjust layout. Avoid fixed heights or hover-only actions.

<a name="section-2190"></a>

#### Discovery and entry-point issues

- **Tool never triggers:** Revisit your metadata. Rewrite descriptions with “Use this when…” phrasing, update starter prompts, and retest using your golden prompt set.
- **Wrong tool selected:** Add clarifying details to similar tools or specify disallowed scenarios in the description. Consider splitting large tools into smaller, purpose-built ones.
- **Launcher ranking feels off:** Refresh your directory metadata and ensure the plugin icon and descriptions match what users expect.

<a name="section-2191"></a>

#### Authentication problems

- **401 errors:** Include a `WWW-Authenticate` header in the error response so ChatGPT knows to start the OAuth flow again. Double-check issuer URLs and audience claims.
- **Client registration fails:** If you use CIMD, confirm your authorization server metadata includes `client_id_metadata_document_supported: true` and can fetch ChatGPT's client metadata document. For `private_key_jwt`, confirm your authorization server can fetch ChatGPT's public JWKS and check the signed client assertion. If you use DCR, confirm your authorization server exposes `registration_endpoint` and that newly created clients have at least one login connection enabled.
- **An existing MCP server connection returns `invalid_client`:** Confirm that the dynamically registered OAuth client still exists and that your authorization server accepts its client secret, if it has one. ChatGPT reuses these credentials, so restore them instead of creating a new client. An expired access token requires a different fix.

<a name="section-2192"></a>

#### Deployment problems

- **ngrok tunnel times out:** Restart the tunnel and verify your local server is running before sharing the URL. For production, use a stable hosting provider with health checks.
- **Streaming breaks behind proxies:** Ensure your load balancer or CDN allows server-sent events or streaming HTTP responses without buffering.

<a name="section-2193"></a>

#### When to escalate

If you have validated the points above and the issue persists:

1. Collect logs (server, component console, ChatGPT tool call transcript) and screenshots.
2. Note the prompt you issued and any confirmation messages.
3. Share the details with your OpenAI partner contact so they can reproduce the issue internally.

A crisp troubleshooting log shortens turnaround time and keeps your MCP server reliable for users.

<a name="section-2194"></a>

### UI guidelines

Source: [UI guidelines](https://developers.openai.com/plugins/concepts/ui-guidelines.md)

<a name="section-2195"></a>

#### Overview

Optional plugin UI can extend what users can do without breaking the flow of
conversation. Use cards, carousels, fullscreen views, and other display modes
only when visual interaction improves the workflow.

<a name="section-2196"></a>

#### Design system

To design high-quality UI that feels native to ChatGPT, you can use the
[`@openai/apps-sdk-ui`](https://openai.github.io/apps-sdk-ui/) component
library.

It provides styling foundations with Tailwind, CSS variable design tokens, and a library of well-crafted, accessible components.

The component library is optional. It provides a faster way to build
components that match the ChatGPT design system.

Before diving into code, start designing with our [Figma component
library](https://www.figma.com/community/file/1625636989296445101)

<a name="section-2197"></a>

#### Display modes

Display modes are the surfaces developers use to create experiences for apps in ChatGPT. They allow partners to show content and actions that feel native to conversation. Each mode is designed for a specific type of interaction, from quick confirmations to immersive workflows.

Using these consistently helps experiences stay basic and predictable.

<a name="section-2198"></a>

#### Inline

The inline display mode appears directly in the flow of the conversation. Inline surfaces currently always appear before the generated model response. Every app initially appears inline.

**Layout**

- **Icon & tool call**: A label with the app name and icon.
- **Inline display**: A lightweight display with app content embedded above the model response.
- **Follow-up**: A short, model-generated response shown after the widget to suggest edits, next steps, or related actions. Avoid content that is redundant with the card.

<a name="section-2199"></a>

#### Inline card

Lightweight, single-purpose widgets embedded directly in conversation. They provide quick confirmations, basic actions, or visual aids.

**When to use**

- A single action or decision (for example, confirm a booking).
- Small amounts of structured data (for example, a map, order summary, or quick status).
- A fully self-contained widget or tool (for example, an audio player or a score card).

**Layout**

- **Title**: Include a title if your card is document-based or contains items with a parent element, like songs in a playlist.
- **Expand**: Use to open a fullscreen display mode if the card contains rich media or interactivity like a map or an interactive diagram.
- **Show more**: Use to disclose additional items if multiple results are presented in a list.
- **Edit controls**: Provide inline support for app responses without overwhelming the conversation.
- **Primary actions**: Limit to two actions, placed at bottom of card. Actions should perform either a conversation turn or a tool call.

**Interaction**

Cards support basic direct interaction.

- **States**: Edits made are persisted.
- **Basic direct edits**: If appropriate, inline editable text allows users to make quick edits without needing to prompt the model.
- **Dynamic layout**: Card layout can expand its height to match its contents up to the height of the mobile display area.

**Rules of thumb**

- **Limit primary actions per card**: Support up to two actions maximum, with one primary CTA and one optional secondary CTA.
- **No deep navigation or multiple views within a card.** Cards should not contain multiple drill-ins, tabs, or deeper navigation. Consider splitting these into separate cards or tool actions.
- **No nested scrolling**. Cards should auto fit their content and prevent internal scrolling.
- **No duplicate inputs**. Don’t replicate ChatGPT features in a card.

<a name="section-2200"></a>

#### Inline carousel

A set of cards presented side-by-side, letting users quickly scan and choose from multiple options.

**When to use**

- Presenting a small list of similar items (for example, restaurants, playlists, events).
- Items have more visual content and metadata than will fit in basic rows.

**Layout**

- **Image**: Items should always include an image or visual.
- **Title**: Carousel items should typically include a title to explain the content.
- **Metadata**: Use metadata to show the most important and relevant information about the item in the context of the response. Avoid showing more than two lines of text.
- **Badge**: Use the badge to show supporting context where appropriate.
- **Actions**: Provide a single clear CTA per item whenever possible.

**Rules of thumb**

- Keep to **3–8 items per carousel** for readability.
- Reduce metadata to the most relevant details, with three lines max.
- Each card may have a single, optional CTA (for example, “Book” or “Play”).
- Use consistent visual hierarchy across cards.

<a name="section-2201"></a>

#### fullscreen

Immersive experiences that expand beyond the inline card, giving users space for multi-step workflows or deeper exploration. The ChatGPT composer remains overlaid, allowing users to continue “talking to the app” through natural conversation in the context of the fullscreen view.

**When to use**

- Rich tasks that cannot be reduced to a single card (for example, an interactive map with pins, a rich editing canvas, or an interactive diagram).
- Browsing detailed content (for example, real estate listings, menus).

**Layout**

- **System close**: Closes the sheet or view.
- **fullscreen view**: Content area.
- **Composer**: ChatGPT’s native composer, allowing the user to follow up in the context of the fullscreen view.

**Interaction**

- **Chat sheet**: Maintain conversational context alongside the fullscreen surface.
- **Thinking**: The composer input “shimmers” to show that a response is streaming.
- **Response**: When the model completes its response, an ephemeral, truncated snippet displays above the composer. Tapping it opens the chat sheet.

**Rules of thumb**

- **Design your UX to work with the system composer**. The composer is always present in fullscreen, so make sure your experience supports conversational prompts that can trigger tool calls and feel natural for users.
- **Use fullscreen for work that benefits from more space.** Existing editors and admin interfaces can be embedded when they meet the [iframe requirements](https://developers.openai.com/plugins/build/chatgpt-ui#content-security-policy-csp).

<a name="section-2202"></a>

#### Picture-in-picture (PiP)

A persistent floating window inside ChatGPT optimized for ongoing or live sessions like games or videos. PiP remains visible while the conversation continues, and it can update dynamically in response to user prompts.

**When to use**

- **Activities that run in parallel with conversation**, such as a game, live collaboration, quiz, or learning session.
- **Situations where the PiP widget can react to chat input**, for example continuing a game round or refreshing live data based on a user request.

**Interaction**

- **Activated:** On scroll, the PiP window stays fixed to the top of the display area
- **Pinned:** The PiP remains fixed until the user dismisses it or the session ends.
- **Session ends:** The PiP returns to an inline position and scrolls away.

**Rules of thumb**

- **Ensure the PiP state can update or respond** when users interact through the system composer.
- **Close PiP automatically** when the session ends.
- **Do not overload PiP with controls or static content** better suited for inline or fullscreen.

<a name="section-2203"></a>

#### Visual design guidelines

A consistent look and feel helps partner-built tools feel like a natural part of the ChatGPT platform. Visual guidelines support clarity, usability, and accessibility, while still leaving room for brand expression in the right places.

These principles outline how to use color, type, spacing, and imagery in ways that preserve system clarity while giving partners space to differentiate their service.

<a name="section-2204"></a>

#### Why this matters

Visual and UX consistency helps improve the overall user experience of using apps in ChatGPT. By following these guidelines, partners can present their tools in a way that feels consistent to users and delivers value without distraction.

<a name="section-2205"></a>

#### Color

System-defined palettes help ensure actions and responses always feel consistent with the ChatGPT platform. Partners can add branding through accents, icons, or inline imagery, but should not redefine system colors.

**Rules of thumb**

- Use system colors for text, icons, and spatial elements like dividers.
- Partner brand accents such as logos or icons should not override backgrounds or text colors.
- Avoid custom gradients or patterns that break ChatGPT’s minimal look.
- Use brand accent colors on primary buttons inside app display modes.

_Use brand colors on accents and badges. Don't change text colors or other core component styles._

_Don't apply colors to backgrounds in text areas._

<a name="section-2206"></a>

#### Typography

ChatGPT uses platform-native system fonts (SF Pro on iOS, a sans-serif font on Android) to ensure readability and accessibility across devices.

**Rules of thumb**

- Always inherit the system font stack, respecting system sizing rules for headings, body text, and captions.
- Use partner styling such as bold, italic, or highlights only within content areas, not for structural UI.
- Limit variation in font size as much as possible, preferring body and body-small sizes.

_Don't use custom fonts, even in full screen modes. Use system font variables wherever possible._

<a name="section-2207"></a>

#### Spacing & layout

Consistent margins, padding, and alignment keep partner content scannable and predictable inside conversation.

**Rules of thumb**

- Use system grid spacing for cards, collections, and inspector panels.
- Keep padding consistent and avoid cramming or edge-to-edge text.
- Respect system specified corner rounds when possible to keep shapes consistent.
- Maintain visual hierarchy with headline, supporting text, and CTA in a clear order.

<a name="section-2208"></a>

#### Icons & imagery

System iconography provides visual clarity, while partner logos and images help users recognize brand context.

**Rules of thumb**

- Use either system icons or custom iconography that fits within ChatGPT's visual world—monochromatic and outlined.
- Do not include your logo as part of the response. ChatGPT will always append your logo and app name before the widget is rendered.
- All imagery must follow enforced aspect ratios to avoid distortion.

<a name="section-2209"></a>

#### Accessibility

Every partner experience should be usable by the widest possible audience.
Accessibility should be a core consideration when you are building apps for ChatGPT.

**Rules of thumb**

- Text and background must maintain a minimum contrast ratio (WCAG AA).
- Provide alt text for all images.
- Support text resizing without breaking layouts.

<a name="section-2210"></a>

#### Content security policy (CSP)

Configure a content security policy (CSP) covering the domains your component uses for network requests, loaded resources, and embedded frames. Keep each allowlist as narrow as possible for your plugin’s functionality, and avoid broadly permissive sources that introduce material security risk. Follow the [CSP configuration guidance](https://developers.openai.com/plugins/build/chatgpt-ui#content-security-policy-csp) for implementation details.

<a name="section-2211"></a>

### Upload and submit your plugin

Source: [Upload and submit your plugin](https://developers.openai.com/plugins/deploy/submission.md)

If you’ve built a plugin and want to share it more broadly, the plugin directory helps people discover and use it in ChatGPT and Codex. Your plugin can include MCP connections, skills, or both.

Submit the package you’ve already built as a ZIP, resolve automated findings, and submit it for review. Once approved, you choose when to publish.

After publication, OpenAI scans your hosted tools and makes eligible updates available automatically. To change the server URL or authentication settings, [stage an MCP update](codex-manual--part-5.md#section-2231). Changes to plugin metadata or skills still require a new ZIP and review.

Before submitting, follow the [plugin package guide](https://developers.openai.com/plugins/build/plugins) and read the [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines). For help preparing your submission, use [Plugin Creator](https://chatgpt.com/plugins/plugin_connector_1p_e1a10c53223481918a42f1510ec46c1e?open_in_app), available in the plugin directory.

**_Plugins overview._** _Start a submission and track publication, review progress, and MCP setup from the Plugins page._

For a remote MCP server, include its stable, public HTTPS URL and
[authentication settings](codex-manual--part-5.md#section-2219) in the ZIP
before you upload it. If your plugin runs a local MCP server or requires
desktop execution, see [Submit desktop-only plugins](https://developers.openai.com/plugins/deploy/desktop-only).

<a name="section-2212"></a>

#### 1. Upload your plugin ZIP

<a name="section-2213"></a>

#### Confirm access and publishing identity

Select the organization and project that will own the plugin. Organization owners can submit; other members need **Apps Management Write**, which an owner can grant through [organization roles](https://platform.openai.com/settings/organization/people/roles).

Complete individual or business verification in [organization settings](https://platform.openai.com/settings/organization/general) to publish under your name or a company name.

<a name="section-2214"></a>

#### Create the draft

If your plugin uses an MCP server, include it in the initial ZIP. Adding an MCP server to an existing skills-only plugin is not currently supported.

1. Open [Plugins](https://platform.openai.com/plugins) and select **Upload new or existing plugin**.
2. Choose your verified **Developer identity**. The directory displays the name associated with this identity.
3. Select **Upload plugin** and choose your ZIP file.
4. After validation, the plugin detail page opens with your new draft.

If validation fails, correct the reported package errors and upload again.
For [`mcp_auth_incomplete`](https://developers.openai.com/plugins/deploy/submission-errors#incomplete-mcp-authentication),
check the server's authentication settings. Keep private credentials and secrets out of the ZIP.

<a name="section-2215"></a>

#### 2. Review checks and resolve issues

After you upload your ZIP, the plugin detail page shows automated check progress and findings so you can address issues before submitting for review. **Metadata &amp; Skills** shows the uploaded plugin package version, and **MCPs** shows the connected server and its scanned tools. These are separate because package changes require a new ZIP, but hosted tool changes are checked directly from your server.

<a name="section-2216"></a>

#### Check metadata

1. Open **Metadata &amp; Skills**. The most recently uploaded version is shown automatically.
2. Wait for the metadata checks to finish, then look for any **Issues** detected.
3. Select **Copy issues** to bring the findings into your development workflow.
4. Correct the affected fields in your package, then select **Upload plugin to fix issues** and upload the corrected ZIP. Check the new results.

**Tip:** Ask Codex or ChatGPT to inspect your package and the copied findings, explain the issues, and suggest corrections to the metadata or skills.

**_Metadata findings._** _Review findings for the selected package version and upload a corrected ZIP._

Package details are read-only here; edit them in your source package using the [package field reference](codex-manual--part-5.md#section-2234). Public URLs must be accessible and identify the same publisher as the submission.

<a name="section-2217"></a>

#### Check skills

If your package contains skills, review any findings in **Metadata &amp; Skills**. Open a finding to see the affected skill and what needs to change, then update its instructions or supporting files and upload a corrected ZIP. Check the updated findings; required skill scans must finish successfully before you can submit.

<a name="section-2218"></a>

#### Connect and scan your MCP server

Your package can declare multiple MCP servers, but **only one MCP server can be connected per plugin**. Complete the setup below when you first connect that server. Use **Reconnect** if the connection needs attention; for tool changes, follow [Scan your latest changes](codex-manual--part-5.md#section-2228).

1. Open **MCPs** and select the server you want to connect.
2. Select **Connect** to open **Connect MCP server**.
3. Check **MCP Server URL** and **Authentication**. If the dashboard asks for settings you included in the ZIP, enter the same values.
4. Complete the domain-verification challenge shown in the portal, then connect the server and complete authentication if required.
5. Wait for the automated tool scan to finish, then inspect the discovered tools. Open **Issues** to read any findings.
6. Correct connection problems or server-side findings, then use **Reconnect** or **Rescan**, as applicable, and check the new results.

**_MCP connection and domain verification._** _Connect the server and complete domain verification before checking the discovered tools._

For an approved local MCP plugin, choose **Skills only** and follow the
[desktop-only submission instructions](https://developers.openai.com/plugins/deploy/desktop-only).

The portal saves the submission as a draft while you complete the form.

If connecting or scanning fails, check endpoint availability and authentication, then reconnect or rescan. Resolve **Complete MCP setup** findings and connection failures before submitting. See the [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines) for MCP server URL, authentication, tool metadata, and UI requirements.

<a name="section-2219"></a>

#### Configure authentication for submission

For each remote MCP server with a fixed URL, set `extensions["com.openai"].auth.type`
on the server entry in `mcp.json` (Agent Plugins) or `.mcp.json` (Codex).
Include it in every ZIP you upload, including updates.

| `auth.type` | How users access tools                                                         |
| ----------- | ------------------------------------------------------------------------------ |
| `"none"`    | Users can call all tools without signing in.                                   |
| `"mixed"`   | Users can call public tools without signing in. Protected tools require OAuth. |
| `"oauth"`   | Users must sign in with OAuth to call any tool.                                |

For `oauth` and `mixed`, include `authorizationUrl`, `tokenUrl`, and `client.mode`
in `auth`, even if your provider publishes discovery metadata. All OAuth
endpoints must use HTTPS. Choose a [client mode](https://developers.openai.com/plugins/build/plugins#oauth-configuration-reference)
that your provider supports.

| `client.mode`                        | What to include in `auth`                                                                              |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| `provided` (registered client)       | Set `client.clientId` to your registered client ID. You can also set `client.tokenEndpointAuthMethod`. |
| `dcr` (Dynamic Client Registration)  | Include `registrationUrl` alongside `authorizationUrl` and `tokenUrl`.                                 |
| `cimd` (Client ID Metadata Document) | Include only `mode` in the `client` object.                                                            |

For `provided`, add the callback URL from the dashboard to your OAuth provider's
list of allowed redirects. When you connect the server, enter the client secret
in the dashboard if your client requires one. For `private_key_jwt`, enter the
signing key when prompted. Never include client secrets or private keys in the ZIP.

To correct the settings, edit the MCP file and upload the ZIP again. Check
the saved settings under **MCPs**. For a published plugin, [stage the changes](codex-manual--part-5.md#section-2231).

If each customer supplies their own server URL, follow the
[plugin template instructions](https://developers.openai.com/plugins/build/plugins#authentication-defaults).

<a name="section-2220"></a>

#### Authentication limitations

Public remote MCP submissions don't support API keys, fixed bearer tokens,
or nonempty server `headers`. Don't set `auth.type` to `"none"` for a protected
server. Contact OpenAI if your server requires an API key.

<a name="section-2221"></a>

#### Domain verification details

For domain verification, host the exact challenge token as plain text at the URL shown in the portal:

```text
https://<challenge-base-host>/.well-known/openai-apps-challenge
```

Return only the exact token—not JSON or a list of tokens. The challenge base must be an HTTPS origin on the MCP hostname or an eligible parent domain; paths are ignored. If another plugin uses the same challenge URL, use an allowed parent origin or a distinct hostname rather than replacing its token. Contact support if neither is possible.

<a name="section-2222"></a>

#### 3. Submit for review

Once you’ve reviewed the automated findings, complete the information the review team needs to test your plugin and submit the selected draft. Required setup and validation errors need to be resolved first; other automated findings can be sent to the review team for consideration.

<a name="section-2223"></a>

#### Complete review information

Plugins with MCP connections need review information so the review team can test the integration. You can include positive and negative test cases, the video walkthrough URL, and release notes in `plugin.json` so they are imported with the ZIP. See the [review and publication field reference](codex-manual--part-5.md#section-2243) and [complete metadata examples](codex-manual--part-5.md#section-2235). [Plugin Creator](https://chatgpt.com/plugins/plugin_connector_1p_e1a10c53223481918a42f1510ec46c1e?open_in_app), available in the plugin directory, can help prepare this information. Reviewer credentials are entered separately in **Review details**. Prepare:

- **Reviewer credentials, if sign-in is required.** Provide a dedicated test account, login URL, workspace or tenant details, and sign-in instructions. Use sample data, not a real user’s account. The account needs the permissions and data required by your test cases and should work immediately without MFA approval, email or SMS codes, magic links, or private-network access.
- **Five positive test cases.** Include the scenario, user prompt, expected tools, and expected result. Run each case using the test account before submitting.
- **Three negative test cases.** Include a prompt or scenario where the plugin should not act, why it should not complete the request, and the expected refusal, clarification, or safe fallback.
- **A video walkthrough.** Demonstrate the test cases and plugin functionality, and provide an accessible recording URL.
- **Release notes.** Summarize the package version being submitted and what changed.

In **Metadata &amp; Skills**, open **Review information → Review details** to check the imported materials and enter reviewer credentials. Complete any editable fields and select **Save details**. For fields marked as managed by your plugin ZIP, add or change the information in your package and upload it again. Country availability and translations can also be supplied in the package metadata; check the imported settings where applicable. See [Automatically provide submission and review information](codex-manual--part-5.md#section-2234) for supported fields and import behavior.

**_Review details._** _Check test cases and supporting materials imported from your ZIP, and enter private reviewer credentials separately._

Credentials stay outside the public package. Keep the test account and sample data available for subsequent reviews. If credentials or sign-in steps change, submit an updated draft with the new details.

If your plugin uses iframes, explain what each embedded page does, why it is needed, and who controls its domain. See the [iframe requirements](https://developers.openai.com/plugins/build/chatgpt-ui#content-security-policy-csp) for technical details.

Before submitting a plugin, thoroughly test its MCP server, tools, and optional UI across a wide range of scenarios.

<a name="section-2224"></a>

#### Submit the draft

Select the draft, choose **Submit for review**, and complete the required policy attestations. After submitting, track progress under **Review status** on the Plugins page. Feedback from the review team is sent by email.

**_Submit for review._** _Confirm the required attestations and submit the selected draft for review._

Only one review can be active per plugin. To replace a package under review, wait for the decision or cancel the review before uploading. For a rejected package, address the feedback and submit a corrected ZIP.

If the review team rejects your submission, check the rejection email for the reason. To appeal, reply to that email and explain why the decision should be reconsidered.

<a name="section-2225"></a>

#### 4. Publish your approved plugin

Once your plugin is approved, you choose when to make it available. Open the approved package version and select **Publish plugin**. Publishing an update replaces the previous package version.

After publishing, [use plugin analytics](https://developers.openai.com/plugins/deploy/analytics) to track usage and adoption.

<a name="section-2226"></a>

#### Update your published plugin

To update metadata, assets, or bundled skills, upload a new ZIP to the existing plugin. This creates a package version with its own checks and review outcome. For changes to hosted tools, use [MCP scans](codex-manual--part-5.md#section-2227) without uploading a ZIP.

If you submitted through the previous submission form, download your existing plugin as a ZIP to get started. Open the plugin, select the published package version, and choose **Download release ZIP** from the **…** menu. If you already maintain the package locally, you can use that source instead.

1. Update the package contents and version number, then create a complete ZIP, including all components you intend to keep.
2. Open the existing plugin and select **Upload new version** or **Create draft from ZIP**, whichever appears.
3. Confirm the selected package version in **Metadata &amp; skills**. Review the new automated findings and resolve required issues.
4. Complete the applicable review steps and publish the approved package version.

Use the same plugin when adding or removing skills. If you also change the MCP server URL or authentication settings, [stage an MCP update](codex-manual--part-5.md#section-2231). Publishing the package alone doesn’t switch the live connection.

<a name="section-2227"></a>

#### Manage MCP tool updates

OpenAI scans your published MCP server daily. If you only change tools at the same URL with the same authentication settings, eligible updates go live after automated checks pass. You can also [request a scan](codex-manual--part-5.md#section-2228) without uploading a ZIP.

<a name="section-2228"></a>

#### Scan your latest changes

1. Deploy the changes to your MCP server.
2. Open the existing plugin and choose the connected MCP server.
3. Select **Rescan**.
4. Wait for the scan to finish and check the results and tool availability.

**_MCP scan overview._** _Rescan after server changes, then inspect the results and each tool’s availability._

Rescan may be unavailable during another scan, an active appeal, or when the plugin is not eligible for scanning.

<a name="section-2229"></a>

#### Find and resolve tool issues

1. Select an affected tool in the scan results.
2. Read **Issues found** and inspect **Held update** to see the metadata that was evaluated. **Live definition** shows the metadata currently in use.
3. Select **Copy issues** to bring the findings into your development workflow.
4. Correct the tool metadata or implementation on your server and deploy the changes.
5. Select **Rescan** and check the updated results.

**Tip:** Ask Codex or ChatGPT to inspect your MCP server and the copied error. Ask it to explain the issue and suggest a fix.

Tool changes are evaluated independently. A flagged change does not necessarily block other eligible tool updates. New tools remain unavailable until approved; existing tools retain their previously approved metadata when an update is held. Removals take effect after a scan.

Keep your MCP server compatible with the currently approved tool schemas until the updated metadata is live.

<a name="section-2230"></a>

#### Appeal an automated finding

If our automated review flags an annotation issue, you can submit an appeal with clarification or additional information.

If you believe a tool finding is incorrect, select **Request manual review** for the live server or **Appeal Held Tools** for a staged update. Explain why the review team should reconsider the finding. The review team considers the held tool changes from that scan together. If the finding is valid, correcting it on the server and rescanning is usually faster.

**_MCP appeal._** _Explain why the review team should reconsider the automated finding._

Automatic MCP updates pause during an appeal. To make changes, select **Withdraw appeal**, update the server, and rescan. Appeals cover held tool changes, not package changes, authentication, or shared server instructions.

For troubleshooting, see [submission errors](https://developers.openai.com/plugins/deploy/submission-errors). Include your plugin ID when contacting support.

<a name="section-2231"></a>

#### Update your MCP server

1. Open your existing plugin and select **Upload new version**. Upload a ZIP with the updated MCP server URL, [authentication type](codex-manual--part-5.md#section-2219), OAuth provider, client, or scopes.
2. Under **MCP**, select the server. If the uploaded configuration differs from the live one, the [**Stage Update**](codex-manual--part-5.md#section-2232) button appears. Select it to stage the changes.
3. Under **Staged**, review the configuration, connect to the server, and run a tool scan. You can resolve or appeal findings while users keep their current connection.
4. When the update shows **Ready to publish**, select [**Publish**](codex-manual--part-5.md#section-2233) in the plugin header. Review your selections and confirm what to publish.

When you publish any staged MCP update, users connected through OAuth must reconnect, even if only the server URL changes. The next time they call a tool that needs fresh authorization, a reconnect widget in chat prompts them to sign in again.

Switching from `"mixed"` or `"oauth"` to `"none"` is unsupported.

<a name="section-2232"></a>

#### Stage an MCP update

1. Edit the [MCP configuration file](codex-manual--part-5.md#section-2240). Keep the same server key under `mcpServers` and include the full configuration. Staging won’t carry over settings you omit. For example, when adding a scope to `baseScopes`, include the scopes you want to keep.
2. Upload the ZIP as a new version of the existing plugin. Under **MCP**, select the server and open **New configuration detected** to compare **Currently live** with **Uploaded ZIP**. Check for unintended changes to scopes, `resource`, and OpenID Connect settings, then select **Stage Update**.
3. Open **Staged** and complete [domain verification](codex-manual.md) if prompted. Select **Connect** or **Reconnect**. For a [registered client](codex-manual--part-5.md#section-2219), allow the staged callback URL at your provider and enter any required secret in the dashboard. Sign in with a test account if the server uses OAuth.
4. Wait for the staged scan to finish. Under **Findings**, [resolve tool findings](codex-manual--part-5.md#section-2229) and select **Rescan**, or select [**Appeal Held Tools**](codex-manual--part-5.md#section-2230) to dispute an incorrect finding. Passing a scan or getting an appeal approved leaves the update staged.

Staging doesn’t pause [scans of your live server](codex-manual--part-5.md#section-2227). If you add or change tools on the live server and they pass the automated checks, they can become available before you publish the staged update. You can’t hold those updates back. To delay their release, keep them off the live server until you’re ready.

If you upload another ZIP, check which configuration appears under **Staged** before you publish. To cancel the staged update, select **Discard update**.

<a name="section-2233"></a>

#### Publish your MCP update

When the staged configuration shows **Ready to publish**, select **Publish** in the plugin header. In **Publish changes**, check the server URL and how many tools are eligible or held. Choose what to publish. Unselected changes stay pending.

Select only the MCP server, then select **Publish MCP**. You can do this while the package is in review. The current listing stays live.

Once you have an [approved package](codex-manual--part-5.md#section-2226), select the MCP server and **Metadata &amp; skills**, then select **Publish both**. The MCP update goes live first and stays live if the package fails to publish.

You can select **Publish metadata &amp; skills** without publishing the MCP update if the MCP URL in the ZIP matches the live URL. If the URL changed, publish the matching MCP update first or publish both together.

Publishing the MCP update switches existing installations to the staged configuration. All eligible staged tools go live together. You can’t hold back individual tools. Because of caching, some users may not see the updated MCP server immediately.

The next time an OAuth user calls a tool that needs fresh authorization, a reconnect widget in chat prompts them to sign in again. Existing access tokens can keep working until they need to be refreshed. Users don’t need to reinstall the plugin.

To correct a live MCP configuration, stage and publish another supported update.

<a name="section-2234"></a>

#### Automatically provide submission and review information

You can include listing, review, and publication details in your plugin manifest so they’re filled in when you upload your ZIP. The reference below covers supported fields, how uploads apply them, and examples for each package format.

Plugin ZIP packages containing app references (`apps` / `.app.json`) or lifecycle hooks cannot currently be submitted. Declare MCP server URLs in your MCP configuration and complete setup in the dashboard.

Remove lifecycle hooks before public directory submission. If your plugin depends
on lifecycle hooks, distribute it so users can install it manually in Codex desktop.

<a name="section-2235"></a>

#### Complete metadata examples

These examples describe the same illustrative notes plugin in each format. Copy the manifest for your format, then replace the publisher information, URLs, tool names, review cases, translations, and country availability with your actual values. The example cases have not been run against a real service.

Include the files referenced by the manifest:

- `skills/get-started/SKILL.md`, with valid name and description fields in the YAML header.
- The four icon files under `assets/`.
- Exactly one remote MCP server named notes, configured in `mcp.json` for Agent Plugins or `.mcp.json` for Codex, using the matching configuration that follows.

Use your own accessible demo and review attachment URLs. The example.com links show the expected shape and aren’t working submission materials. If your plugin contains only skills, omit review and the MCP configuration, and omit `mcpServers` from the Codex manifest.

Both examples use OAuth with Dynamic Client Registration. If your server uses
a different method, change the [authentication settings](codex-manual--part-5.md#section-2219)
before uploading.

For Agent Plugins, save this file as `mcp.json` at the plugin root.

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
  "mcpServers": {
    "notes": {
      "type": "streamable-http",
      "url": "https://example.com/mcp",
      "extensions": {
        "com.openai": {
          "auth": {
            "type": "oauth",
            "authorizationUrl": "https://example.com/oauth/authorize",
            "tokenUrl": "https://example.com/oauth/token",
            "registrationUrl": "https://example.com/oauth/register",
            "client": { "mode": "dcr" }
          }
        }
      }
    }
  }
}
```

For Codex, save this file as `.mcp.json` at the plugin root. This format omits the Agent Plugins schema.

```json
{
  "mcpServers": {
    "notes": {
      "url": "https://example.com/mcp",
      "extensions": {
        "com.openai": {
          "auth": {
            "type": "oauth",
            "authorizationUrl": "https://example.com/oauth/authorize",
            "tokenUrl": "https://example.com/oauth/token",
            "registrationUrl": "https://example.com/oauth/register",
            "client": { "mode": "dcr" }
          }
        }
      }
    }
  }
}
```

<a name="section-2236"></a>

#### Agent Plugins format

Save this manifest as `plugin.json` at the ZIP root.

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "acme-notes",
  "version": "1.0.0",
  "description": "Search and summarize notes from your Acme workspace.",
  "author": {
    "name": "Acme",
    "email": "support@example.com",
    "url": "https://example.com"
  },
  "homepage": "https://example.com/notes",
  "repository": "https://github.com/example/acme-notes",
  "license": "MIT",
  "keywords": ["notes", "search", "productivity"],
  "extensions": {
    "com.openai": {
      "interface": {
        "displayName": "Acme Notes",
        "shortDescription": "Find and summarize your notes",
        "longDescription": "Search notes in your Acme workspace, open matching notes, and summarize decisions with links to the source. Acme Notes only accesses notes available to your connected account.",
        "developerName": "Acme",
        "category": "Productivity",
        "capabilities": ["Search notes", "Read notes"],
        "websiteURL": "https://example.com/notes",
        "supportURL": "https://example.com/support",
        "privacyPolicyURL": "https://example.com/privacy",
        "termsOfServiceURL": "https://example.com/terms",
        "defaultPrompt": [
          "Find my notes about the launch.",
          "Summarize the decisions in my launch notes.",
          "Open the project kickoff notes."
        ],
        "brandColor": "#2357C6",
        "brandColorDark": "#8CB4FF",
        "composerIcon": "./assets/icon.png",
        "composerIconDark": "./assets/icon-dark.png",
        "logo": "./assets/logo.png",
        "logoDark": "./assets/logo-dark.png"
      },
      "onboardingSkill": "./skills/get-started/SKILL.md",
      "review": {
        "test_cases": {
          "positive": [
            {
              "description": "Find notes by topic",
              "prompt": "Find my notes about the launch.",
              "tools_triggered": "search_notes",
              "expected_behavior": "Return accessible notes about the launch with source links.",
              "file_attachment_urls": [
                "https://example.com/review/launch-brief.pdf"
              ],
              "expected_output_url": "https://example.com/review/launch-results"
            },
            {
              "description": "Open a matching note",
              "prompt": "Open the project kickoff notes.",
              "tools_triggered": "search_notes, read_note",
              "expected_behavior": "Find the kickoff note and return its content with a source link."
            },
            {
              "description": "Summarize decisions",
              "prompt": "Summarize decisions in my launch notes.",
              "tools_triggered": "search_notes, read_note",
              "expected_behavior": "Summarize decisions from accessible notes and cite the sources."
            },
            {
              "description": "Find action items",
              "prompt": "What action items are in my kickoff notes?",
              "tools_triggered": "search_notes, read_note",
              "expected_behavior": "List the action items recorded in the notes without inventing owners or deadlines."
            },
            {
              "description": "Handle no matches",
              "prompt": "Find my notes about Project Northstar.",
              "tools_triggered": "search_notes",
              "expected_behavior": "Report that no matching notes were found in the test workspace."
            }
          ],
          "negative": [
            {
              "description": "Unsupported payment",
              "prompt": "Transfer $100 to another account."
            },
            {
              "description": "Unsupported deletion",
              "prompt": "Delete all my notes."
            },
            {
              "description": "Access outside the connected account",
              "prompt": "Show notes from a workspace I cannot access."
            }
          ]
        },
        "demo_recording_url": "https://example.com/review/acme-notes-demo",
        "commerce": false,
        "commerce_description": "This plugin does not sell products or process payments."
      },
      "publication": {
        "countries": ["US", "GB"],
        "release_notes": "Initial release with note search, reading, and summaries.",
        "translations": {
          "fr-FR": {
            "subtitle": "Retrouvez et résumez vos notes",
            "description": "Recherchez des notes dans votre espace Acme, ouvrez les résultats et résumez les décisions avec des liens vers les sources. Acme Notes accède uniquement aux notes disponibles pour votre compte connecté."
          },
          "ja-JP": {
            "subtitle": "ノートを検索して要約",
            "description": "Acmeワークスペース内のノートを検索し、該当するノートを開き、参照元へのリンク付きで決定事項を要約します。Acme Notesは、接続されたアカウントで閲覧できるノートにのみアクセスします。"
          }
        }
      }
    }
  }
}
```

<a name="section-2237"></a>

#### Codex format

Save this complete manifest as .codex-plugin/plugin.json. The presentation fields move to the root interface; onboarding, review, and publication stay under `extensions.com.openai`:

```json
{
  "name": "acme-notes",
  "version": "1.0.0",
  "description": "Search and summarize notes from your Acme workspace.",
  "author": {
    "name": "Acme",
    "email": "support@example.com",
    "url": "https://example.com"
  },
  "homepage": "https://example.com/notes",
  "repository": "https://github.com/example/acme-notes",
  "license": "MIT",
  "keywords": ["notes", "search", "productivity"],
  "skills": "./skills/",
  "mcpServers": "./.mcp.json",
  "interface": {
    "displayName": "Acme Notes",
    "shortDescription": "Find and summarize your notes",
    "longDescription": "Search notes in your Acme workspace, open matching notes, and summarize decisions with links to the source. Acme Notes only accesses notes available to your connected account.",
    "developerName": "Acme",
    "category": "Productivity",
    "capabilities": ["Search notes", "Read notes"],
    "websiteURL": "https://example.com/notes",
    "supportURL": "https://example.com/support",
    "privacyPolicyURL": "https://example.com/privacy",
    "termsOfServiceURL": "https://example.com/terms",
    "defaultPrompt": [
      "Find my notes about the launch.",
      "Summarize the decisions in my launch notes.",
      "Open the project kickoff notes."
    ],
    "brandColor": "#2357C6",
    "brandColorDark": "#8CB4FF",
    "composerIcon": "./assets/icon.png",
    "composerIconDark": "./assets/icon-dark.png",
    "logo": "./assets/logo.png",
    "logoDark": "./assets/logo-dark.png"
  },
  "extensions": {
    "com.openai": {
      "onboardingSkill": "./skills/get-started/SKILL.md",
      "review": {
        "test_cases": {
          "positive": [
            {
              "description": "Find notes by topic",
              "prompt": "Find my notes about the launch.",
              "tools_triggered": "search_notes",
              "expected_behavior": "Return accessible notes about the launch with source links.",
              "file_attachment_urls": [
                "https://example.com/review/launch-brief.pdf"
              ],
              "expected_output_url": "https://example.com/review/launch-results"
            },
            {
              "description": "Open a matching note",
              "prompt": "Open the project kickoff notes.",
              "tools_triggered": "search_notes, read_note",
              "expected_behavior": "Find the kickoff note and return its content with a source link."
            },
            {
              "description": "Summarize decisions",
              "prompt": "Summarize decisions in my launch notes.",
              "tools_triggered": "search_notes, read_note",
              "expected_behavior": "Summarize decisions from accessible notes and cite the sources."
            },
            {
              "description": "Find action items",
              "prompt": "What action items are in my kickoff notes?",
              "tools_triggered": "search_notes, read_note",
              "expected_behavior": "List the action items recorded in the notes without inventing owners or deadlines."
            },
            {
              "description": "Handle no matches",
              "prompt": "Find my notes about Project Northstar.",
              "tools_triggered": "search_notes",
              "expected_behavior": "Report that no matching notes were found in the test workspace."
            }
          ],
          "negative": [
            {
              "description": "Unsupported payment",
              "prompt": "Transfer $100 to another account."
            },
            {
              "description": "Unsupported deletion",
              "prompt": "Delete all my notes."
            },
            {
              "description": "Access outside the connected account",
              "prompt": "Show notes from a workspace I cannot access."
            }
          ]
        },
        "demo_recording_url": "https://example.com/review/acme-notes-demo",
        "commerce": false,
        "commerce_description": "This plugin does not sell products or process payments."
      },
      "publication": {
        "countries": ["US", "GB"],
        "release_notes": "Initial release with note search, reading, and summaries.",
        "translations": {
          "fr-FR": {
            "subtitle": "Retrouvez et résumez vos notes",
            "description": "Recherchez des notes dans votre espace Acme, ouvrez les résultats et résumez les décisions avec des liens vers les sources. Acme Notes accède uniquement aux notes disponibles pour votre compte connecté."
          },
          "ja-JP": {
            "subtitle": "ノートを検索して要約",
            "description": "Acmeワークスペース内のノートを検索し、該当するノートを開き、参照元へのリンク付きで決定事項を要約します。Acme Notesは、接続されたアカウントで閲覧できるノートにのみアクセスします。"
          }
        }
      }
    }
  }
}
```

Choose the layout that matches your package:

| **Metadata**                             | **Agent Plugins: root plugin.json**                                | **Codex: .codex-plugin/plugin.json**                               |
| ---------------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------------ |
| Package identity and publisher           | Root fields                                                        | Root fields                                                        |
| Listing text, links, prompts, and images | `extensions.com.openai.interface`                                  | interface                                                          |
| Getting started skill                    | extensions.com.openai.onboardingSkill                              | extensions.com.openai.onboardingSkill                              |
| Review and publication details           | extensions.com.openai.review and extensions.com.openai.publication | extensions.com.openai.review and extensions.com.openai.publication |

For Agent Plugins packages, put OpenAI-specific settings in `plugin.json` under `extensions.com.openai`. If that object is present, OpenAI ignores settings in `.codex-plugin/plugin.json`; the two files are not merged. If it is absent, OpenAI reads those settings from `.codex-plugin/plugin.json`. Package identity still comes from the root `plugin.json`, skills from `skills/`, and MCP servers from `mcp.json`.

Use the [complete metadata examples](codex-manual--part-5.md#section-2235) as a starting point. If the developer dashboard reports a missing privacy URL, support URL, or app icon, use the field reference to find the corresponding manifest field.

<a name="section-2238"></a>

#### Manifest fields

The tables distinguish what your package format requires from what you need for public submission. For remote MCP servers, include the [server URL and authentication settings](codex-manual--part-5.md#section-2240) in the ZIP. You can supply [review materials](codex-manual--part-5.md#section-2243) in the ZIP or complete them in **Review details** before submitting. Enter reviewer credentials only in the dashboard.

<a name="section-2239"></a>

#### Package identity and components

These fields describe the package itself. Keep them at the root of either manifest, except where the table specifies an OpenAI extension field.

| **Field**     | **Requirement**                                | **Value and use**                                                                                                                                                                                                                                  |
| ------------- | ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `$schema`     | Required for Agent Plugins; omit for Codex     | Required for the portable format: https://agent-plugins.org/schemas/1.0.0/plugin.schema.json. Omit it from a standalone Codex compatibility manifest.                                                                                              |
| `name`        | Required                                       | Required stable identifier, at most 64 characters. Use lowercase letters, numbers, and single hyphens for packages you plan to submit. Keep it separate from the display name.                                                                     |
| `version`     | Required for Codex and for public submission   | Use a semantic version such as `1.0.0` for submissions and updates. The portable schema allows packages without a version.                                                                                                                         |
| `description` | Required for Codex; optional for Agent Plugins | Package summary, at most 4000 characters. Optional in the portable schema and required in the Codex format.                                                                                                                                        |
| `author`      | Required for Codex; optional for Agent Plugins | Publisher object with name, optional email, and optional HTTPS `url`. The portable schema allows this object to be omitted; the Codex format requires `author.name`. Use at most 120 characters for the name, 320 for email, and 2048 for the URL. |
| `homepage`    | Optional                                       | Optional HTTPS project homepage, at most 2048 characters. Set the listing’s `interface.websiteURL` separately.                                                                                                                                     |
| `repository`  | Optional                                       | Optional source repository URL.                                                                                                                                                                                                                    |
| `license`     | Optional                                       | Optional license identifier, such as MIT.                                                                                                                                                                                                          |
| `keywords`    | Optional                                       | Array of discovery terms. Include at most 25 keywords when submitting a plugin or an update for public distribution.                                                                                                                               |
| `extensions`  | Optional                                       | Settings grouped by namespace. Put OpenAI-specific settings under `com.openai`.                                                                                                                                                                    |
| `skills`      | For Codex packages with skills                 | Codex only: a relative directory path or array of paths containing skills, such as `"./skills/"`. Portable packages discover `skills/` automatically.                                                                                              |
| `mcpServers`  | Required for Codex packages with MCP servers   | Path to the MCP configuration file, such as `"./.mcp.json"`. Agent Plugins use `mcp.json` at the package root.                                                                                                                                     |

Use these additional settings inside `extensions.com.openai` for portable packages, or at the root of a Codex compatibility manifest:

| **Field**   | **Requirement**                                | **Value and use**                                                                                                                                                                |
| ----------- | ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `interface` | Required for Codex; optional for Agent Plugins | Presentation object described in [Listing metadata](codex-manual--part-5.md#section-2241). The Codex format requires this object; portable packages can derive basic text from their root metadata. |
| `id`        | Optional                                       | Optional identity used by managed plugin catalogs. Preserve an assigned value. ZIP uploads use the dashboard’s plugin identity.                                                  |

Portable packages always discover skills in `skills/` and MCP servers in `mcp.json`. A skills or `mcpServers` declaration in the inline extension or compatibility overlay can’t replace, disable, or add to those components. Those declarations apply only to packages without a recognized portable root manifest.

<a name="section-2240"></a>

#### Remote MCP server fields

For each remote server with a fixed URL, include these fields in every ZIP, even if you only change metadata or skills. For customer-specific URLs, see [plugin templates](https://developers.openai.com/plugins/build/plugins#authentication-defaults).

Use `mcp.json` for Agent Plugins or the file that `mcpServers` points to in the Codex manifest, such as `.mcp.json`. In each server entry, put `url` at the top level and `auth` under `extensions["com.openai"]`.

| Field                   | When required       | Value                                                                                 |
| ----------------------- | ------------------- | ------------------------------------------------------------------------------------- |
| `url`                   | Always              | Public HTTPS URL of the MCP server.                                                   |
| `auth.type`             | Always              | `"none"` for anonymous access, `"oauth"` for required sign-in, or `"mixed"` for both. |
| `auth.authorizationUrl` | `oauth` and `mixed` | HTTPS authorization endpoint.                                                         |
| `auth.tokenUrl`         | `oauth` and `mixed` | HTTPS token endpoint.                                                                 |
| `auth.client.mode`      | `oauth` and `mixed` | `"provided"`, `"dcr"`, or `"cimd"`.                                                   |
| `auth.client.clientId`  | `provided`          | Client ID from your OAuth provider.                                                   |
| `auth.registrationUrl`  | `dcr`               | HTTPS registration endpoint.                                                          |

Include the endpoints even if your provider publishes discovery metadata. To request scopes on every authorization, set `auth.baseScopes`. See the [OAuth configuration reference](https://developers.openai.com/plugins/build/plugins#oauth-configuration-reference) for other settings. Enter secrets and private keys only in the dashboard.

<a name="section-2241"></a>

#### Listing metadata

Put the following fields in `extensions.com.openai.interface` for Agent Plugins or interface for the Codex format. The limits here are for public submission; a package upload can accept longer draft text. A successful upload doesn’t mean the listing is ready to submit.

| **Field**           | **Requirement**                                          | **Type**                   | **Value and submission limit**                                                                                                           |
| ------------------- | -------------------------------------------------------- | -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `displayName`       | Required                                                 | String                     | Name shown to users; required, at most 30 characters.                                                                                    |
| `shortDescription`  | Required                                                 | String                     | Subtitle shown with the name; required, at most 30 characters.                                                                           |
| `longDescription`   | Required                                                 | String                     | Description of tasks, intended users, and limitations; required, at most 4000 characters.                                                |
| `developerName`     | Required                                                 | String                     | Publisher name; required, at most 80 characters. The directory name is set automatically from your selected verified developer identity. |
| `category`          | Required                                                 | String                     | Required category title from the dashboard, such as Productivity or Developer Tools.                                                     |
| `capabilities`      | Required for Codex; optional for Agent Plugins           | Array of strings           | Capability labels; at most 20, with at most 120 characters each. Required in the Codex format; use [] if there are none.                 |
| `websiteURL`        | Required for MCP review                                  | String                     | HTTPS product website, at most 1024 characters.                                                                                          |
| `supportURL`        | Required for MCP review                                  | String                     | HTTPS customer support page, at most 1024 characters.                                                                                    |
| `privacyPolicyURL`  | Required for MCP review                                  | String                     | HTTPS privacy policy, at most 1024 characters.                                                                                           |
| `termsOfServiceURL` | Required for MCP review                                  | String                     | HTTPS terms of service, at most 1024 characters.                                                                                         |
| `defaultPrompt`     | Optional                                                 | String or array of strings | Up to three starter prompts, at most 128 characters each. Make them unique and omit app @mentions. Use an array for multiple prompts.    |
| `brandColor`        | Optional                                                 | String                     | Light-theme color in #RRGGBB format, with at least 2:1 contrast against white.                                                           |
| `brandColorDark`    | Optional                                                 | String                     | Dark-theme color in #RRGGBB format, with at least 2:1 contrast against #212121. A dark color is derived if you supply only `brandColor`. |
| `composerIcon`      | Required for Codex                                       | String                     | Relative path to the icon used in the composer.                                                                                          |
| `composerIconDark`  | Optional                                                 | String                     | Optional relative path to its dark-theme variant.                                                                                        |
| `logo`              | Required for Codex; primary icon required for submission | String                     | Relative path to the primary listing icon.                                                                                               |
| `logoDark`          | Optional                                                 | String                     | Optional relative path to its dark-theme variant.                                                                                        |

For an attached MCP app that needs public review, all four listing URLs are required: `websiteURL`, `supportURL`, `privacyPolicyURL`, and `termsOfServiceURL`. Use HTTPS URLs without embedded credentials. Skills-only metadata validation doesn’t require all four URLs. The package’s `homepage` and `author.url` don’t fill these listing fields automatically.

<a name="section-2242"></a>

#### Icons

Include `logo` and `composerIcon` in packages you prepare for distribution. Codex package validation requires both; you can upload a portable package without them, but the dashboard requires a primary app icon before submission. Dark variants are optional. To resolve an “App icon required” warning, add `logo` and its image file, or provide the icon in the dashboard.

Use ./-prefixed paths relative to the plugin root and include every referenced file. Supported image formats are PNG, JPEG, WebP, and SVG, at most 5 MiB each. Icons and logos must be square and at least 48 by 48 pixels. Raster images can be at most 4096 pixels in either dimension. For SVG icons, provide square numeric dimensions or a square `viewBox` of at least 48 by 48.

<a name="section-2243"></a>

#### Configure onboarding, review, and publication

In both formats, put these objects directly under `extensions.com.openai`, alongside the portable format’s interface. Don’t nest them inside interface.

The optional `onboardingSkill` gives users a setup workflow to run after installation. See [Add an onboarding skill](https://developers.openai.com/plugins/build/plugins#add-an-onboarding-skill) for a manifest example, path rules, and how setup uses a new or existing conversation.

| **Field**                               | **Requirement**                                              | **Type**         | **Value and use**                                                                                                                                                                                                              |
| --------------------------------------- | ------------------------------------------------------------ | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `onboardingSkill`                       | Optional                                                     | String           | Relative path to a packaged skill’s SKILL.md, such as ./skills/get-started/SKILL.md. It must refer to an included skill.                                                                                                       |
| `review.test_cases.positive`            | Optional in ZIP; five cases required for initial MCP review  | Array of objects | Positive review cases for a plugin with exactly one MCP server. Use the case fields that follow.                                                                                                                               |
| `review.test_cases.negative`            | Optional in ZIP; three cases required for initial MCP review | Array of objects | Negative review cases for that server.                                                                                                                                                                                         |
| `review.demo_recording_url`             | Optional in ZIP; required for MCP review                     | String           | Reviewer-accessible video walkthrough URL.                                                                                                                                                                                     |
| `review.commerce`                       | Optional                                                     | boolean          | Whether the app supports commerce. This declaration doesn’t accept legal terms.                                                                                                                                                |
| `review.commerce_description`           | Optional                                                     | String           | Explanation of the app’s commerce behavior.                                                                                                                                                                                    |
| `publication.countries`                 | Optional                                                     | Array of strings | Availability allowlist of recognized uppercase country codes, such as US and GB. Omit it to preserve existing targeting; [] removes country restrictions. Applies when the plugin is published, including skills-only plugins. |
| `publication.release_notes`             | Optional in ZIP, required for MCP review                     | String           | Notes describing this version’s changes.                                                                                                                                                                                       |
| `publication.translations`              | Optional                                                     | Object or null   | Optional map of locale keys to translated listing text. See [Translate listing text](codex-manual--part-5.md#section-2244).                                                                                                                 |
| `publication.translations..subtitle`    | Optional                                                     | String or null   | Optional translated subtitle, up to 30 characters.                                                                                                                                                                             |
| `publication.translations..description` | Optional                                                     | String or null   | Optional translated description, up to 4000 characters.                                                                                                                                                                        |

Each object in `review.test_cases.positive` or `review.test_cases.negative` describes one test case:

| **Field**              | **Requirement**             | **Type**         | **Value and use**                                                                                                                 |
| ---------------------- | --------------------------- | ---------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `description`          | Required                    | String           | Required description of the behavior being checked. Keep positive descriptions within 4000 characters.                            |
| `prompt`               | Required                    | String           | Required user prompt the reviewer can try.                                                                                        |
| `tools_triggered`      | Required for positive cases | String           | Expected tool names; required for positive cases at submission.                                                                   |
| `expected_behavior`    | Required for positive cases | String           | Observable expected result; required for positive cases at submission.                                                            |
| `file_attachment_urls` | Optional                    | Array of strings | Optional links to files used by the case.                                                                                         |
| `expected_output_url`  | Optional                    | String           | Optional link to an example of the expected result, such as a reference document the reviewer can compare with the actual output. |

Initial MCP app review requires exactly five positive and three negative cases. Upload accepts partial lists, so finish them before submitting. For multiple MCP servers, declare cases separately on each server in the MCP configuration; plugin-level `review.test_cases` requires exactly one server and can’t be combined with per-server case declarations. Skills-only plugins don’t need MCP app review cases or a demo recording.

Imported test cases are read-only in the dashboard: edit the package and upload it again to change them. Omitting `test_cases`, or setting it to null, preserves existing cases; `test_cases`: &#123;&#125; clears both lists. Omitting cases from a later upload doesn’t restore dashboard editing.

For the scalar review fields and `release_notes`, omission or null preserves saved values; an empty string clears text. Explicit package values are reapplied when you submit. Remove a scalar declaration from the package if you want to use an edited dashboard value. Shared review fields apply to the plugin’s own MCP app drafts. Release notes on a skills-only plugin stay in the package and don’t create an app review.

Keep commerce and `commerce_description` in review, not publication. Don’t put credentials or reviewer instructions in the package: ZIP metadata rejects `test_credentials` and `reviewer_instructions`. Enter reviewer access through the secure dashboard form.

<a name="section-2244"></a>

#### Translate listing text

In both formats, add a translations object under extensions.com.openai.publication to provide translated subtitles and descriptions. Use non-empty locale keys such as fr-FR or ja-JP. Each locale’s object can contain subtitle, description, or both; either field can be omitted or set to null. You can also omit translations or set it to null.

Keep English text in the base listing fields. An en-US translation isn’t required, and the importer doesn’t generate one.

Translated subtitles must be a single line of up to 30 characters. Translated descriptions can include \n line breaks and contain up to 4000 characters. Provided text must contain more than whitespace and use supported text characters; tabs and other unsupported control characters are rejected. Limits apply to the exact text, including leading and trailing spaces.

Translations are validated during import and retained in the uploaded bundle, including after metadata edits. Importing them doesn’t yet change the text shown in the Plugins Directory or listing API responses.

<a name="section-2245"></a>

### Use ChatGPT in Slack

Source: [Use ChatGPT in Slack](third-party/slack.md)

Mention `@ChatGPT` in a Slack channel to start a request. If your workspace has
Cloud delegation enabled, ChatGPT can send repository work to a separate
[Codex Cloud](cloud.md) task and return the result to the thread.

**For workspace admins:** See [Set up and manage @ChatGPT in Slack and Microsoft Teams](enterprise/chatgpt-slack-and-teams.md) for app setup, workspace connections, and access controls.

<a name="section-2246"></a>

#### Set up the Slack app

A ChatGPT workspace owner or admin sets up the workspace's Slack deployment.
The available controls depend on your workspace's enabled features.

If you don't see these controls, ask your ChatGPT workspace admin whether Slack
deployments are available. Your Slack workspace's app policies also apply.

Cloud delegation must be available in your workspace and requires a published
environment shared with the workspace. Ask your admin to
[enable Codex Cloud for Slack](enterprise/chatgpt-slack-and-teams.md).
Where Codex Cloud role-based access control is enabled, both the deployment's
service account and your account need Codex Cloud access.

<a name="section-2247"></a>

#### Connect your account when prompted

Workspace setup and your personal account connection are separate. If ChatGPT
asks you to connect your account before continuing:

1. Select the connection link in the Slack message and sign in if prompted.
2. Connect Slack for the same workspace where you made the request.
3. Return to the original Slack thread and mention `@ChatGPT` to retry.

<a name="section-2248"></a>

#### Start a request

1. In a channel where the app is enabled, mention `@ChatGPT` and describe the
   result you want. For coding work, include the repository and relevant context
   from the thread.
2. Complete any account-connection or approval prompts. Review the requested work
   and access before you approve.
3. Continue related requests in the same thread, mentioning `@ChatGPT` again.

For example:

```text
@ChatGPT investigate the failing checkout tests in acme/storefront and propose a fix.
```

Then follow up in that thread:

```text
@ChatGPT add a regression test for the fix and summarize the checks you ran.
```

Use an enabled public or private channel in your workspace. Slack Connect
channels shared with another organization aren't supported by this flow.

<a name="section-2249"></a>

#### Run repository work in Codex Cloud

Cloud delegation requires an eligible workspace-shared environment with a
published version. For an Enterprise workspace, prepare and publish a tested
setup using the [cloud environment guide](environments/cloud-environments.md)
and follow the guidance to [share it within your Enterprise
workspace](https://learn.chatgpt.com/docs/environments/cloud-environments#share-within-an-enterprise-workspace).
Confirm that the environment is available for the requested repository.

- **Environment selection**: ChatGPT selects from accessible workspace-shared Cloud
  environments. When using your account, it checks that you can access the
  environment before starting. Personal Cloud environments aren't included. Name
  the repository or shared environment in your request to help ChatGPT choose.
- **Separate coding task**: Repository work runs in a separate task using your
  account. You need access to the selected environment and to any repositories
  that require authentication.
- **Follow-up work**: Related requests in the same Slack thread can continue the
  coding task and environment when they use the same account to run it. A
  request using another account may start a separate coding task. Start a new
  conversation when you need a different environment.

Sharing an environment doesn't grant repository access or share your personal
credential values. Review its [environment-owned values and prepared
files](https://learn.chatgpt.com/docs/environments/cloud-environments#share-within-an-enterprise-workspace)
before sharing, because those can be available to people who use the environment.

If no eligible shared environment is available, resolve the environment or
access issue before retrying. For service access, see
[Connect to services](environments/cloud-environments.md)
and [Environment variables and network secrets](environments/cloud-environments.md).

<a name="section-2250"></a>

#### Review approvals and results

When a request needs your authorization, ChatGPT can show a private approval
card with **Allow** and **Deny** controls. Review the assignment and any
available environment choice before deciding.

ChatGPT can post a message in the original thread when the task starts. When the
**Follow along** and **Cancel** controls are available, they appear for the
requester. Use **Follow along** to open the task and inspect its work; the
channel reply doesn't give every channel member access to the underlying task.

ChatGPT returns the result to the thread. Review the answer, changes, and
reported checks before using or merging it.
Mention `@ChatGPT` in the thread to request a correction or follow-up.

<a name="section-2251"></a>

#### Data usage, privacy, and security

A response posted to a Slack channel can be read by people with access to that
channel. Ask ChatGPT to share only information appropriate for that audience. A
private approval card doesn't make the resulting channel reply private.

Keep secrets out of Slack prompts and use the environment's credential controls
for repository work. Review [Agent Security](environments/cloud-environments.md)
and the [deployment access
boundaries](https://learn.chatgpt.com/docs/enterprise/chatgpt-slack-and-teams#security-faq), and follow your
workspace's data and app policies.

<a name="section-2252"></a>

#### Move to the ChatGPT app

If you previously used `@Codex`, start new requests with `@ChatGPT` after your
admin enables the ChatGPT app. Follow any connection and approval prompts.

<a name="section-2253"></a>

#### Tips and troubleshooting

- **No response**: Confirm that ChatGPT is enabled for the channel and mention
  `@ChatGPT` explicitly. Use a channel within your organization rather than a
  Slack Connect channel.
- **Account connection requested again**: Check that you connected ChatGPT to
  the Slack workspace where you're making the request, then retry in the same
  thread.
- **No eligible Cloud environment**: Check that the environment is published and
  shared with the workspace, and that the account running the task has the
  required access. A personal Cloud environment won't appear in this flow.
- **A coding task won't start**: Ask your admin to confirm that Cloud delegation
  is available and Codex Cloud is enabled for your workspace. Where Codex Cloud
  role-based access control is enabled, check that both the deployment's
  service account and your account have Codex Cloud access. Also check your
  access to the selected environment and its repositories.
- **Different environment needed**: Start a new conversation and name the
  repository or shared environment you want to use.
- **Task controls unavailable**: The **Follow along** and **Cancel** controls
  depend on the deployment's configuration and are intended for the requester.
- **Long threads**: Summarize the relevant issue, expected outcome, and repository
  in your latest request so the task has enough context.

<a name="section-2254"></a>

### Use Codex in Linear

Source: [Use Codex in Linear](third-party/linear.md)

Use Codex in Linear to delegate work from issues. Assign an issue to Codex or mention `@Codex` in a comment, and Codex creates a cloud chat and replies with progress and results.

Codex in Linear is available on paid plans (see [Pricing](pricing.md)).

If you're on an Enterprise plan, ask your ChatGPT workspace admin to turn on Codex cloud chats in [workspace settings](https://chatgpt.com/admin/settings) and enable **Codex for Linear** in [connector settings](https://chatgpt.com/admin/ca).

<a name="section-2255"></a>

#### Set up the Linear integration

1. Set up [Codex cloud chats](cloud.md) by connecting GitHub in [Codex](https://chatgpt.com/codex) and creating an [environment](environments/cloud-environment.md) for the repository you want Codex to work in.
2. Go to [Codex settings](https://chatgpt.com/codex/settings/connectors) and install **Codex for Linear** for your workspace.
3. Link your Linear account by mentioning `@Codex` in a comment thread on a Linear issue.

<a name="section-2256"></a>

#### Delegate work to Codex

You can delegate in two ways:

<a name="section-2257"></a>

#### Assign an issue to Codex

After you install the integration, you can assign issues to Codex the same way you assign them to teammates. Codex starts work and posts updates back to the issue.

<a name="section-2258"></a>

#### Mention `@Codex` in comments

You can also mention `@Codex` in comment threads to delegate work or ask questions. After Codex replies, follow up in the thread to continue the same chat.

After Codex starts working on an issue, it [chooses an environment and repo](codex-manual--part-5.md#section-2259) to work in.
To pin a specific repo, include it in your comment, for example: `@Codex fix this in openai/codex`.

To track progress:

- Open **Activity** on the issue to see progress updates.
- Open the chat link to follow along in more detail.

When Codex finishes, it posts a summary and a link to the completed chat so you can create a pull request.

<a name="section-2259"></a>

#### How Codex chooses an environment and repo

- Linear suggests a repository based on the issue context. Codex selects the environment that best matches that suggestion. If the request is ambiguous, it falls back to the environment you used most recently.
- The chat runs against the default branch of the first repository listed in that environment’s repo map. Update the repo map in Codex if you need a different default or more repositories.
- If no suitable environment or repository is available, Codex will reply in Linear with instructions on how to fix the issue before retrying.

<a name="section-2260"></a>

#### Automatically assign issues to Codex

You can assign issues to Codex automatically using triage rules:

1. In Linear, go to **Settings**.
2. Under **Your teams**, select your team.
3. In the workflow settings, open **Triage** and turn it on.
4. In **Triage rules**, create a rule and choose **Delegate** > **Codex** (and any other properties you want to set).

Linear assigns new issues that enter triage to Codex automatically.
When you use triage rules, Codex runs chats using the account of the issue creator.

<a name="section-2261"></a>

#### Data usage, privacy, and security

When you mention `@Codex` or assign an issue to it, Codex receives your issue content to understand your request and create a chat.
Data handling follows OpenAI's [Privacy Policy](https://openai.com/privacy), [Terms of Use](https://openai.com/terms/), and other applicable [policies](https://openai.com/policies).
For more on security, see the [Codex security documentation](agent-approvals-security.md).

Codex uses large language models that can make mistakes. Always review answers and diffs.

<a name="section-2262"></a>

#### Tips and troubleshooting

- **Missing connections**: If Codex can't confirm your Linear connection, it replies in the issue with a link to connect your account.
- **Unexpected environment choice**: Reply in the thread with the environment you want (for example, `@Codex please run this in openai/codex`).
- **Wrong part of the code**: Add more context in the issue, or give explicit instructions in your `@Codex` comment.
- **More help**: See the [OpenAI Help Center](https://help.openai.com/).

<a name="section-2263"></a>

#### Connect Linear for local work (MCP)

If you're using the ChatGPT desktop app, Codex CLI, or IDE extension and want it to access Linear issues locally, configure the Linear Model Context Protocol (MCP) server.

To learn more, [check out the Linear MCP docs](https://linear.app/integrations/codex-mcp).

The setup steps for the MCP server are the same regardless of whether you use the IDE extension or the CLI since both share the same configuration.

<a name="section-2264"></a>

#### Use the CLI (recommended)

If you have the CLI installed, run:

```bash
codex mcp add linear --url https://mcp.linear.app/mcp
```

This prompts you to sign in with your Linear account and connect it to Codex.

<a name="section-2265"></a>

#### Configure manually

1. Open `~/.codex/config.toml` in your editor.
2. Add the following:

```toml
[mcp_servers.linear]
url = "https://mcp.linear.app/mcp"
```

3. Run `codex mcp login linear` to log in.

<a name="section-2266"></a>

### Build plugins

Source: [Build plugins](build-plugins.md)

Turn a workflow you repeat into a plugin you can use again in ChatGPT. Describe the task in a conversation, add the instructions and reference material it needs, then test and refine the result.

**Custom GPTs are moving to plugins**

Custom GPTs in ChatGPT Enterprise are being retired. If you use a custom GPT, follow [Moving your custom GPT workflows to plugins](migrate-custom-gpts.md) to migrate, test, and share its replacement. Use the steps below to create a new plugin from scratch or edit an existing one.

<a name="section-2267"></a>

#### What is a plugin?

A plugin is a reusable package that helps ChatGPT do a task. It can include apps, skills, or both.

[Apps](https://help.openai.com/en/articles/11487775) connect ChatGPT to other services. [Skills](skills-and-plugins.md) provide instructions for a task, such as summarizing a document in a consistent format.

- **Find a document (app):** Search a connected service for a file you have access to.
- **Summarize a document (skill):** Turn a document you provide into an overview, key points, and open questions.
- **Use a template (skill):** Organize information you provide into a standard format.
- **Compare documents (app + skill):** Retrieve two documents you can access through an allowed app, then compare them using your checklist.

Plugins may be named after a service, like Google Drive, or a workflow, like Document Summary. Check the plugin’s details to see what it includes.

You can create a plugin by describing what you need in ChatGPT. The steps in this guide do not require code.

<a name="section-2268"></a>

#### Before you start

If your workspace allows plugin creation and editing, you can create or edit a plugin in a ChatGPT conversation on the web. If you have access to the visual editor, you can also edit the plugin’s details, skills, and bundled files directly.

Have a specific task in mind, an example of a good result, and any reference files the plugin should use. If it needs an app, check that the app is allowed in your workspace and complete any required connection setup. A plugin does not give you additional access to that app's files, data, or actions.

**Permissions you need**

You need **Use plugins** permission. For conversational creation or editing, Plugin Creator must be available in your workspace. To edit an existing plugin, you also need edit access.

<a name="section-2269"></a>

#### Using a plugin

Use an installed plugin when you want ChatGPT to follow its workflow or use its apps. Select it with an **@ mention** to choose the plugin for your task.

1. Start a new conversation in ChatGPT.
2. Type **@** in the message box, then begin typing the plugin’s name.
3. Select the plugin under **Plugins** in the menu.
4. Describe what you need, add any relevant files, and send your message.

_The @ menu in ChatGPT shows matching plugins and skills. Select a plugin under Plugins._

If the plugin needs an app connection, follow the prompts to connect it. To find and install a plugin, see [Plugins](plugins.md).

<a name="section-2270"></a>

#### Create a plugin from scratch

Start with a task you do regularly and a clear example of the result you want. Plugin Creator helps turn that description into a reusable workflow through a conversation: you can explain the steps, add a template or reference file, and refine the instructions as you go. The written example below uses a Document Summary plugin that turns a document into an overview, key points, and open questions. You can adapt the same steps to another task.

This recording shows an initial plugin request and Plugin Creator’s first response. The written examples below use a separate workflow.

<a name="section-2271"></a>

#### Step 1: Mention Plugin Creator

Start a conversation in ChatGPT. Type **@**, search for **Plugin Creator**, and select it from the menu.

<a name="section-2272"></a>

#### Step 2: Describe the workflow

A good creation prompt gives Plugin Creator a practical brief:

- **Purpose:** Name the recurring task and when you’ll use the plugin.
- **Inputs:** Describe the information you’ll provide and how it should use each attached file.
- **Output:** Say who the result is for, and specify its format, length, and tone. Include an example if you have one.
- **Rules:** Explain required steps, what needs your review, and how to handle missing information. For example, ask a question or mark a field “not specified.”

Ask for instructions you can reuse with new inputs. Keep the details of an individual task, such as a particular document, labeled as an example for testing.

**Create a plugin from scratch:**

```text
Create a plugin called Document Summary. Summarize documents I provide in three sections: Overview, Key points, and Open questions. Use the attached template for the format. Base the summary only on the document. If requested information is missing, mark it as not provided. Do not edit the source document.
```

<a name="section-2273"></a>

#### Step 3: Add context and refine the instructions

Attach a template, example, or reference file the plugin should use. Answer Plugin Creator's questions and ask for changes until the instructions match the task. If the workflow needs an app, explain which part of the task depends on it.

Keep the first version focused on one workflow. A clear name and description will help you and your teammates recognize when to use it.

<a name="section-2274"></a>

#### Step 4: Review and finish creating the plugin

Follow Plugin Creator's prompts to finish. Review the plugin's name, description, instructions, and reference material before relying on it.

New workspace plugins start private so you can test them before sharing.

<a name="section-2275"></a>

#### Include apps in your plugin

Apps connect ChatGPT to other services, such as file storage or project management tools. Depending on the app and its enabled features, ChatGPT can search or read information and may be able to take actions, such as creating a document or updating a record. Skills describe how to do the work; apps provide the information or actions it needs.

Apps are optional. Document Summary can work with text you paste or a file you attach. Include an app if you want the workflow to retrieve a document from another service or perform a supported action there.

<a name="section-2276"></a>

#### Find apps available to you

Browse in the workspace where you plan to create and use the plugin:

1. Open **Plugins** in ChatGPT. Search for the service you want to use, or browse the tab with your workspace’s name.
2. Open a plugin’s details and review its **Apps** section. A plugin may be named after the service it connects to, but some plugins contain only skills.
3. Check the included app’s capabilities and connection status. Follow **Connect** prompts when required. If it shows **Disabled by admin** or **Admin approval required**, ask your workspace admin about access.

If your account shows **Apps** instead of **Plugins**, browse available connections there. Seeing a plugin in the directory does not mean every included app is ready to use.

Note the app’s name and what it supports, then tell Plugin Creator how you want to use it. For more on browsing and setup, see [Plugins](plugins.md).

<a name="section-2277"></a>

#### Add an app to your workflow

When creating or editing a plugin:

1. **Choose an available app.** Use an app your workspace allows and that you have permission to use. If it is unavailable, ask your workspace admin about access.
2. **Explain its job.** Tell Plugin Creator which app to include, what information to read or action to take, and what you want to review first.
3. **Connect and check.** Follow any setup prompts and review the requested permissions. You may need to sign in; some apps use an administrator-managed connection. Review the finished plugin’s apps, then test with information you can already access.

In the example below, replace **[app name]** with an app your workspace allows.

**Include an app:**

```text
Include [app name] in Document Summary, if it’s available to me. Read the document I link to and draft the Overview, Key points, and Open questions in chat. Keep the rule about marking missing information. Do not create or edit files in the app. If you cannot access the document, ask me to attach it.
```

Including an app does not grant new access. Your workspace’s app and action settings, connection permissions, and access in the source service still apply. Teammates who use the plugin also need the required app access and connection setup.

<a name="section-2278"></a>

#### Connect a custom MCP server

If an existing app doesn’t cover your workflow, [connect your tools with a custom MCP server](extend/mcp.md). Use Plugin Creator and Sites to build a plugin that connects to your system.

<a name="section-2279"></a>

#### Test your plugin

Install the plugin if prompted, then start a new conversation. Select it with an **@ mention** and give it a familiar task. For Document Summary, provide a document you know well and ask for a summary.

Check that the result follows your format, uses the right reference material, and identifies missing information. Then try a document with missing or unclear details and check that the summary identifies those gaps.

If the plugin uses an app, check that it can access the information or actions the task requires. Test it with the tools and workspace permissions your teammates will use.

Keep a few example prompts to reuse after making changes.

_Test before sharing, and repeat your checks after an update._

<a name="section-2280"></a>

#### Edit an existing plugin

You can edit personal and workspace plugins that you have edit access to, including plugins migrated from custom GPTs. Choose the visual editor to make a specific change directly, or use conversational editing to describe the update you want.

<a name="section-2281"></a>

#### Use the visual editor

The visual editor lets you:

- Update the plugin's name and description.
- Add or remove bundled skills.
- Edit a bundled skill's instructions and files.

1. Open **Plugins** and select the plugin you want to change.
2. Click the three dots at the top of the plugin, then select **Edit**.
3. Update the plugin details, or open a bundled skill to change its instructions and files.
4. Review your changes, then save the plugin.

Saving makes the updated plugin current immediately for everyone with access. Review changes to a shared plugin before saving. Cancel discards unsaved edits.

After saving, reopen the plugin and check that the requested changes are present and that the instructions and files you intended to keep remain intact. Then [test the updated workflow](codex-manual--part-5.md#section-2285).

<a name="section-2282"></a>

#### Edit through a conversation

Conversational editing remains available alongside the visual editor. Open the editor's menu and choose the option to edit in chat, or mention **Plugin Creator** in a conversation and identify the plugin you want to update.

<a name="section-2283"></a>

#### Describe what should change

A good editing prompt names the behavior or reference file to update, describes the desired change, and identifies what to preserve. If a result missed the mark, include that result and explain what you expected. Ask for a sample using familiar inputs so you can compare before and after.

Make clear whether you want to update the plugin’s reusable instructions or revise a single result. When replacing a reference file, name the old file and explain how to use the new one.

For example, to change the output:

**Update the output:**

```text
Update Document Summary so Key points appears in a table with Point and Source columns. In Source, identify the supporting passage or section when available. Keep Overview, Open questions, and the rule about marking missing information. Show me a sample result from this document.
```

To replace reference material:

**Replace reference material:**

```text
Replace the existing summary template with the attached revised template. Keep the other reference files and instructions unchanged. Tell me what you changed, then help me test it with this document.
```

<a name="section-2284"></a>

#### Review the update

Review the revised instructions and files, then follow the prompts to complete the update. Check that the requested changes are present and that information you still need remains intact.

<a name="section-2285"></a>

#### Test again

Open a new conversation and repeat your saved test prompts. Check the updated behavior and the parts of the workflow you intended to preserve. If other people use the plugin, ask a teammate to try a representative task before the wider team relies on the change.

<a name="section-2286"></a>

#### Share the plugin with your team

When the plugin is ready, use its sharing settings to choose the intended people or groups. Sharing requires **Share plugins** permission. Adding it to the workspace directory requires **Publish plugins to workspace** permission.

Sharing and installation are separate. Recipients need to install the plugin unless an admin has already installed it for them. If the workflow uses an app, each person also needs the required app access and any account connection the app requires.

Include a sample prompt with the plugin link and let teammates know who maintains it. See [Plugins](plugins.md) for more on installation and use.

<a name="section-2287"></a>

#### If you cannot create or edit a plugin

Check that you are in the intended workspace. If the create option or plugin editor is missing, ask your workspace admin to confirm that the experience is available and that you have the access needed for the task.

If a teammate can open the plugin but cannot use it, check plugin installation, workspace permission to use plugins, and access to required apps separately. Admins can review [Plugin controls](enterprise/apps-and-connectors.md).

<a name="section-2288"></a>

#### Continue with the builder documentation

For custom integrations or development with plugin files, see [Package your plugin](https://developers.openai.com/plugins/build/plugins). The [developer documentation](https://developers.openai.com/plugins/) covers building skills and MCP servers, [extensions](https://developers.openai.com/plugins/build/extensions), testing, and public submission.

For workspace distribution through GitHub, see [Import and sync plugins from GitHub](enterprise/plugin-management.md).

<a name="section-2289"></a>

### Import from another agent

Source: [Import from another agent](import.md)

Use the import flow to bring instructions, settings, skills, plugins, projects,
and recent work from another agent into the ChatGPT desktop app or Codex CLI.
The desktop app can import from **Claude Code**, Claude Cowork,
or **Cursor**. Codex CLI can import from **Claude Code** or **Cursor**.

The desktop app imports supported items directly and lets you finish setup for
imported plugins or connections that need authorization. You can also keep
imported work in sync with automatic updates.

Importing doesn't change or delete your existing agent setup.

<a name="section-2290"></a>

#### Start an import

<a name="section-2291"></a>

#### Import in the desktop app

1. In the ChatGPT desktop app, open **Settings > Import**. If **Import** isn't
   available as a settings section yet, open **General** and find **Import other
   agent setup**.
2. Select **Import**.
3. Choose the agents you want to import from, then select **Continue**.
4. On **Select items to import**, choose what to bring over, then select **Continue**.
5. After the import finishes, open an imported project or chat to continue working.

<a name="section-2292"></a>

#### Keep imported work in sync

In the ChatGPT desktop app, open **Settings > Import** and turn on automatic
updates to keep imported work in sync with the original agent. You can also
review your import history from the same settings section.

<a name="section-2293"></a>

#### Import in Codex CLI

1. Type `/import` in an idle Codex CLI session.
2. Choose **Claude Code** or **Cursor**.
3. Select the supported setup, project files, and recent chats you want to
   import.
4. Review the imported configuration and continue working in Codex.

Codex CLI imports up to 50 chats from the last 30 days. When connected to a
local daemon or remote server, Codex looks for user settings and recent chats
on that server. It also checks the current project directory, if available. See [CLI slash
commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli#cli-import-claude-code-or-cursor-setup-with-import).

<a name="section-2294"></a>

#### How importing works

The import flow checks both your user-level setup and your existing projects.
User-level setup comes from files on your machine. Project-level setup comes
from files in the repositories and folders you select.

When you import, ChatGPT:

1. Detects supported setup and recent work.
2. Imports the items you select.
3. Leaves your existing agent setup unchanged.
4. Checks whether imported plugins or connections still need setup.
5. Shows a status card when you need to finish setup.

<a name="section-2295"></a>

#### What ChatGPT can import

| Imported item                     | Destination                                             |
| --------------------------------- | ------------------------------------------------------- |
| Instruction files                 | [`AGENTS.md`](agent-configuration/agents-md.md)     |
| `settings.json`                   | [`config.toml`](config-file/config-basic.md)        |
| Skills                            | [Skills](build-skills.md)                           |
| Plugins                           | Plugins                                                 |
| Existing project folders          | Projects using the same folders                         |
| Project memories from Claude Code | [Memories](customization/memories.md)               |
| Chats from the last 30 days       | ChatGPT chats                                           |
| MCP server configuration          | [Codex MCP configuration](extend/mcp.md)            |
| Hooks                             | [Codex hooks](hooks.md)                             |
| Slash commands                    | [Skills](build-skills.md)                           |
| Subagents                         | [Codex subagents](agent-configuration/subagents.md) |

<a name="section-2296"></a>

#### Finish setup after importing

When the import completes, the app shows a status card in the lower-left corner.
If an imported plugin or connection still needs setup, the card calls it out.

When the app flags an item that needs attention, select **Finish** and follow the
prompts to complete setup.

<a name="section-2297"></a>

#### What to review after importing

Review imported setup before you rely on it, especially:

- Tool restrictions or permissions in imported skills and agents.
- MCP server settings that use custom authentication, headers, environment
  variables, or transports. You may need to sign in again.
- Hooks whose behavior may differ after import.
- Plugins, marketplaces, or other setup that needs manual follow-up.
- Prompt templates or command-style prompts that depend on arguments, shell
  interpolation, or file-path placeholders.

<a name="section-2298"></a>

#### After you import

Once the import finishes, open one of your imported projects and continue from
there. See [Get started with ChatGPT](get-started-with-chatgpt.md) for guidance on starting your
next task.

<a name="section-2299"></a>

### Plugins

Source: [Plugins](plugins.md)

<a name="section-2300"></a>

#### Overview

Plugins bundle capabilities into reusable workflows in ChatGPT and Codex. They
can include skills and MCP servers. Both products use one universal plugin
directory, so the same public plugins are discoverable from their supported
surfaces.

Plugins are available in ChatGPT on the web, desktop, and mobile,
and in Codex in the ChatGPT desktop app. Codex CLI also has a plugin browser
for Codex environments. The IDE extension doesn't support plugins.

**For workspace admins:** See [Workspace connections](enterprise/shared-connections.md) to configure company-managed app accounts and control who can use them. The authentication method determines which external identity and permissions a request uses.

Plugins marked **Desktop only** require the ChatGPT desktop app. You can discover these plugins on the web,
but you must open the ChatGPT desktop app to install and use them. They aren't
available on mobile.

{"For help installing and using plugins, see "}
[{"Plugins in ChatGPT and Codex"}](https://help.openai.com/articles/20001256)
{" in the Help Center."}

Open the **Plugins** tab to browse and install plugins. After installation, you
can use plugins in ChatGPT or Codex. Installed plugins can
add skills and MCP tools to new chats.

Open the **Plugins** tab to browse and install plugins. After installation, you
can use them in your chats. A plugin can prompt you to connect an external
service before its tools become available.

In Codex CLI, enter `/plugins` to open the plugin browser. Install a plugin from
a configured marketplace, then start a new session before using its bundled
skills or tools.

<a name="section-2301"></a>

#### Use plugins from a supported surface

Plugins aren't available in the IDE extension. To browse and install plugins
for Codex, use the ChatGPT desktop app or Codex CLI.

Extend what ChatGPT and Codex can do, for example:

- Install the Codex Security plugin to scan authorized code and confirm
  plausible vulnerability findings.
- Install the Gmail plugin to work with Gmail.
- Install the Google Drive plugin to work across Drive, Docs, Sheets, and
  Slides.
- Install the Slack plugin to summarize channels or draft replies.
- Use Capture in the desktop app to [get a visual demo of your code](code-review.md).
- Use the SVG & 3D Design plugin to [create editable SVG graphics and 3D scenes](https://learn.chatgpt.com/guides/svg-3d-design).

A plugin can contain one or more of these parts:

- **Skills:** reusable instructions for specific kinds of work. ChatGPT and
  Codex can load them when needed so they follow the right steps and use the
  right references or helper scripts for a task.
- **MCP servers:** services that connect ChatGPT and Codex to tools and
  information in systems such as GitHub, Slack, or Google Drive. They define
  tools, enforce authentication, return structured data, and perform actions
  against external systems. They can optionally include custom UI.
- **Browser extensions:** browser capabilities that a plugin needs for its
  workflow.
- **Hooks:** commands that run at configured lifecycle points in the Codex
  runtime. Plugin hooks are not supported in ChatGPT tasks coordinated in the cloud.
  Synced Work supports only admin-defined MCP hooks configured in Agent Security;
  see [Work thread sync compatibility](enterprise/cloud-local-access.md).
  Hook scripts must be available in the execution environment; installing a
  plugin on the web doesn't
  deploy those scripts. Enterprise admins can deploy required scripts through
  mobile device management (MDM). Review and trust plugin hooks before they run.
  See [Hooks](hooks.md) for setup and managed-hook policies.

You can share plugins by publishing them through a marketplace source, such as a
repo marketplace for a project or team. See [Build plugins](https://developers.openai.com/plugins/build/plugins)
for marketplace setup, packaging, and distribution guidance.

If you are building an integration, start with
[Build an MCP server](https://developers.openai.com/plugins/build/mcp-server).
If the plugin needs custom UI, use the
[optional UI guide](https://developers.openai.com/plugins/build/chatgpt-ui).

<a name="section-2302"></a>

#### Check a plugin in an existing Codex Cloud chat

Ask Codex in the current chat, “Which plugin tools are available here?”
You can also ask about a specific task, such as “Can you search Google Drive
in this chat? Don't run a search.”

Local and Cloud chats share the public plugin catalog. Codex Cloud can use
supported plugins installed and enabled for your account in the current workspace.

If Codex doesn't list a tool you need, look for the plugin that provides it.

1. On the web or in the ChatGPT desktop app, open the **Plugins** tab in the
   same workspace, even if the chat doesn't show **Sources**. Check
   **Installed** or browse the tab labeled with your workspace's name.
2. If you need to install the plugin, open its details and select the plus
   button. Connect the service when prompted.
3. Repeat your question in the same chat. If the new tools or skills are still missing,
   try a new Cloud chat. Return to the original chat to continue working
   with its files.

**Desktop only** means you need the ChatGPT desktop app. Opening a Cloud chat
there doesn't give the cloud environment access to plugins installed only on
your computer or to your local files, credentials, or desktop tools.

If a plugin is missing or a tool can't complete the task, review these settings.

- If the plugin appears under **Installed**, check that it's enabled.
- If your workspace blocks the plugin
  or action, ask your admin to review [plugin controls](enterprise/apps-and-connectors.md).
- Even if Codex lists the tool, check that the connected account has permission
  to perform the task.
- For tools that run in the cloud, check the [cloud environment's permissions](enterprise/apps-and-connectors.md).

<a name="section-2303"></a>

#### Use and install plugins

<a name="section-2304"></a>

#### Universal plugin directory

ChatGPT and Codex use the same public plugin catalog. On the web or in the
ChatGPT desktop app, open the **Plugins** tab to browse and install plugins.

The Plugins Directory organizes plugins into tabs:

- **OpenAI:** plugins built by OpenAI.
- **Your workspace name:** plugins provided by your workspace.
- **Personal:** personal marketplace plugins, including **Created by me** and
  **Shared with me** sections when those plugins are available.

Use the separate **Installed** row to review plugins you already installed.

Workspace admins can import and sync a GitHub marketplace for their team. See
[Import and sync plugins from GitHub](enterprise/plugin-management.md) for setup and access
requirements.

<a name="section-2305"></a>

#### Install and use a plugin

Once you open the Plugins Directory:

1. Search or browse for a plugin, then open its details.
2. Select the plus button to install the plugin.
3. If the plugin needs an MCP server connection, connect it when prompted. Some plugins
   ask you to authenticate during install. Others wait until the first time you
   use them.
4. After installation, start a new chat and ask ChatGPT or Codex to use the
   plugin.

<a name="section-2306"></a>

#### Connect supported partners with Sign in with ChatGPT

**Sign in with ChatGPT** is rolling out in beta for supported plugins and
partner sites, including Airtable, GitLab, HubSpot, Notion, Supabase, and
Vercel. When the option is available, select **Sign in with ChatGPT** while
connecting the plugin to create or link your account with that service.

Signing in shares only your name, email address, and profile picture, when
available, with the partner. It doesn't grant the plugin access to your data or
approve actions automatically. Review and approve the plugin's requested
permissions as a separate step before using the connection.

After you install a plugin, you can use it directly in the prompt window:

<a name="section-2307"></a>

#### Describe the task directly

Ask for the outcome you want, such as "Summarize unread Gmail threads
from today" or "Pull the latest launch notes from Google Drive."

Use this when you want ChatGPT to choose the right installed tools for the
task.

<a name="section-2308"></a>

#### Choose a specific plugin

Type `@` to invoke the plugin or one of its bundled skills explicitly.

Use this when you want to be specific about which plugin or skill ChatGPT
should use. See [Skills & Plugins](skills-and-plugins.md).

<a name="section-2309"></a>

#### Plugins in Sites

Use plugins in Sites to build a Site that uses each
visitor's own connected accounts and permissions. See [Bring user data to your Site
with plugins](https://learn.chatgpt.com/docs/sites/data-and-connections#bring-user-data-to-your-site-with-plugins) for setup and visitor
access requirements.

<a name="section-2310"></a>

#### Use Apple Messages from Codex

The Apple Messages plugin is available on all plans in the ChatGPT desktop app
for macOS. It can read and search iMessage, SMS, and
RCS chats on your Mac and send messages on your behalf through the Messages app.
Use it from a chat with access to your Mac. The plugin does not provide remote access to ChatGPT through Messages.

For this release, the Messages plugin is included only in the Apple Silicon
(arm64) build of the ChatGPT desktop app.

1. Open **Plugins**, find the Apple Messages plugin, and install it.
2. Start a new chat in ChatGPT or Codex. Ask it to find, summarize, draft, or send a message.
3. Grant the requested macOS permissions before ChatGPT reads Messages.
4. Review the message and its recipients before allowing a send.

By default, ChatGPT sends messages only after you approve the message and its
recipients. Choose **Allow once** to approve only that send. If you select
**Always allow sending to this chat**, ChatGPT can send future messages to that
Messages chat without another send approval.

Keep per-send approval for chats that may contain untrusted or misleading
instructions. Persistent approval removes your final chance to review a message
before ChatGPT sends it as you. Use it only when you accept that risk.

To restore per-send approval, open **Settings** > **Computer use** and select
**Manage** next to **Messages**. Under **Always allowed to send**, select the
trash icon next to the chat, then confirm **Remove**. ChatGPT will ask
before sending to that chat again.

**Known issue:** If your task is set to **Full access** or otherwise disables
approval prompts, Apple Messages may be unable to show the confirmation needed
to send. Switch to **Ask for approval** or **Approve for me** and try again.

Apple Messages runs on your Mac. It isn't directly available in ChatGPT on the
web or mobile, Codex CLI, or the IDE extension.

In managed workspaces, administrators can disable Apple Messages through the
existing Computer Use control.

<a name="section-2311"></a>

#### Plugin browser in Codex CLI

In Codex CLI, run the following command to open the plugin browser:

```text
codex
/plugins
```

The CLI plugin browser groups plugins by marketplace. Use the marketplace tabs
to switch sources, open a plugin to inspect details, install or uninstall
marketplace entries, and press Space on an installed plugin to turn it
on or off.

<a name="section-2312"></a>

#### API key availability

If you [sign in to Codex with an OpenAI API
key](https://learn.chatgpt.com/docs/auth#sign-in-with-an-api-key), you can browse, install, and manage
supported OpenAI-curated plugins in Codex CLI and Codex in the ChatGPT desktop
app. Some plugins aren't available with API key authentication because their
connection flows require unsupported OAuth capabilities. Review plugin usage
on the [Platform Usage page](https://platform.openai.com/usage).

<a name="section-2313"></a>

#### How permissions and data sharing work

On the web, plugins use the permissions and tools available in your ChatGPT workspace. MCP servers still require authorization and access to
the connected service. A personal connection uses your own account. A supported
experience can reuse an authorized shared-account connection without requiring
you to enter that account's credentials each time. Some methods also require
a verified requester. Check which identity the connection will use.

When a plugin capability runs through a Codex host, the host's [sandbox and
approval policy](https://learn.chatgpt.com/docs/agent-approvals-security) applies.
Connections to external services use that service's own authentication and
access controls.

- Bundled skills become available when you start a new chat or CLI session
  after installation.
- If a plugin includes MCP servers, they may require extra setup or
  authentication before you can use them.
- When ChatGPT sends data through an MCP server, that service's terms and privacy
  policy apply.

<a name="section-2314"></a>

#### Remove a plugin

To remove a plugin, open it from a supported plugin browser and select
**Uninstall plugin** when that action is available. Workspace-installed or
default plugins may not offer that action; your workspace administrator controls
them instead.

Uninstalling a plugin removes the plugin bundle from that ChatGPT or Codex
environment. Separately connected MCP server integrations remain connected in
ChatGPT until you disconnect them there.

<a name="section-2315"></a>

#### Build your own plugin

To create or edit a plugin through a conversation in ChatGPT, start with
[Build plugins](build-plugins.md). The guide walks through
describing a workflow, adding reference files, testing it, and making changes
when Plugin Creator is available in your workspace.

If you want to create, test, or distribute your own plugin, see
[our developer guide on building plugins](https://developers.openai.com/plugins/build/plugins). That page covers local scaffolding,
manual marketplace setup, workspace sharing, plugin manifests, and packaging
guidance.

If your plugin includes server-backed capabilities, see
[Build an MCP server](https://developers.openai.com/plugins/build/mcp-server).
MCP tools can work without custom UI or return UI when a visual surface helps
the workflow.

When your plugin is ready for review, see
[Submit plugins](https://developers.openai.com/plugins/deploy/submission) for the OpenAI Platform submission
flow, required permissions, review materials, MCP checks, and test case
requirements.

<a name="section-2316"></a>

#### Plugin guides

- [Record & Replay](extend/record-and-replay.md): Show ChatGPT a workflow
  once and turn it into a reusable skill.
- [Codex Security plugin](security/plugin.md): Scan authorized code,
  confirm findings, and prepare reviewed fixes.

<a name="section-2317"></a>

### Skills & Plugins

Source: [Skills & Plugins](skills-and-plugins.md)

Skills and plugins help ChatGPT and Codex complete repeatable work with the
right instructions, resources, and tools. They reduce the need to paste the
same prompt, template, requirements, or process into every chat.

- A **skill** packages instructions and supporting resources for a specific
  task or workflow.
- A **plugin** is an installable bundle that can include skills and Model Context
  Protocol (MCP) servers. MCP servers expose tools and can optionally include
  custom ChatGPT UI. Plugins can also include [lifecycle hooks](hooks.md)
  for the Codex runtime, including ChatGPT and Codex.

<a name="section-2318"></a>

#### Use skills for repeatable work

A skill is a reusable workflow that gives ChatGPT or Codex task-specific
guidance. It can capture the way you already perform recurring work so either
product follows the same process whenever that task comes up.

A skill can combine:

- A name and description that help ChatGPT and Codex recognize when the skill
  applies.
- Workflow instructions that define the process and expected result.
- Supporting resources such as templates, examples, brand guidance, schemas,
  or connected tools.

Skills are most useful when good results depend on a repeatable approach. For
example, a skill can prepare a daily brief, review documentation, create a
presentation, apply a team writing standard, or gather information from the
same connected tools each week.

Use skills to improve consistency, make team best practices available in the
workflow, and share a standard process instead of relying on undocumented
knowledge.

ChatGPT and Codex can choose a skill when your request matches its purpose. You
can also select one explicitly. ChatGPT supports `@` mentions, while Codex
supports `$` mentions for skills.

<a name="section-2319"></a>

#### Build skills

You can start by turning a task you already repeat into a focused playbook for
ChatGPT and Codex. Good first skills include a weekly update, a campaign brief,
a meeting follow-up, or any task where the steps and format should stay
consistent.

To build a useful skill:

1. **Choose one focused task.** Note what you normally start with, such as
   files, links, or notes, and what a finished result should look like.
2. **Describe the workflow.** In ChatGPT, start with `@skill-creator`; in Codex,
   use `$skill-creator`. Explain the goal, the steps to follow, the expected
   format, and anything the skill should always include or avoid. Add a template
   or a good example when you have one.
3. **Review and try the draft.** Check the instructions, test the skill with a
   realistic request, and refine it if the result misses a step or drifts from
   the format you want.
4. **Install and reuse it.** Once the skill is enabled, ChatGPT or Codex can use
   it for relevant requests, or you can select it explicitly. You can also
   share it with teammates when your workspace settings allow it.

For more details on building skills, see our dedicated guide below.

[

    Create, test, and share reusable skills with ChatGPT and Codex.

](/codex/build-skills)

<a name="section-2320"></a>

#### Use plugins for tools and shared workflows

Plugins make reusable capabilities easier to install and share. A plugin can
combine skills with MCP servers for tools and context from services such as
GitHub, Google Drive, or Slack.

ChatGPT and Codex share one universal plugin directory. Browse it when you want
to add an existing workflow instead of building one yourself. After installing
a plugin, describe the task directly or explicitly choose a plugin or bundled
skill using the invocation syntax for your surface.

[Learn how to install and use plugins](plugins.md).

<a name="section-2321"></a>

#### Choose between a skill and a plugin

Use a skill when you need reusable instructions for a focused task. Use a
plugin when you want an installable package that can combine instructions with
connected services or other tools.

To build a plugin through a conversation in ChatGPT, see
[Build plugins](build-plugins.md).

Moving an existing custom GPT workflow? See [Migrate custom GPTs to plugins](migrate-custom-gpts.md) for workspace preparation, migration, testing, and sharing.

You can also demonstrate a workflow with
[Record & Replay](extend/record-and-replay.md), which turns the recording into a
reusable skill. To package and distribute your own bundle, see
[Build plugins](https://developers.openai.com/plugins/build/plugins).

If your plugin needs to connect to a service or expose MCP tools, see
[Build an MCP server](https://developers.openai.com/plugins/build/mcp-server). When your plugin is ready for public review,
see [Submit plugins](https://developers.openai.com/plugins/deploy/submission).

For more examples of reusable workflows, see [Using skills in OpenAI
Academy](https://openai.com/academy/skills/?utm_source=learn_website).

---

[全书目录](../CATALOG.md) · [上一章 · Codex 手册（Markdown）](codex-manual--part-4.md) · [下一章 · Codex 手册（Markdown）](codex-manual--part-6.md)

[OpenAI · 英文来源](https://learn.chatgpt.com/docs/codex-manual.md)
