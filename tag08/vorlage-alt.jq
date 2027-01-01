{
  model: "qwen3-0.6b",
  max_tokens: 32,
  temperature: 0,
  messages: [
    {role: "user", content: ("Kunde: " + $kunde + "\nZeit: " + $zeit + "\n\n" + $text + "\n\n" + $frage)}
  ]
}
