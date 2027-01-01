{
  model: "qwen3-0.6b",
  max_tokens: 300,
  ignore_eos: true,
  temperature: 0,
  messages: [
    {role: "user", content: ($text + "\n\nFasse den Text zusammen.")}
  ]
}
