{
  model: "qwen3-0.6b",
  max_tokens: 256,
  temperature: 0,
  messages: [
    {role: "user", content: ($frage + "\n\n" + $text)}
  ]
}
