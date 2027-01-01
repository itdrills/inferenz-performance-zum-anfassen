{
  model: "qwen3-0.6b",
  max_tokens: 32,
  temperature: 0,
  messages: [
    {role: "user", content: ("Worum geht es in diesem Text?\n\n" + $text)}
  ]
}
