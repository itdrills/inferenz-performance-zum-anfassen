{
  model: "qwen3-0.6b",
  max_tokens: 24,
  temperature: 0,
  messages: [
    {role: "user", content: (
      $text[0:3100]
      + "\n\nDie Nummer des Schließfachs lautet 7776.\n\n"
      + $text[3100:]
      + "\n\nWie lautet die Nummer des Schließfachs? Antworte nur mit der Zahl."
    )}
  ]
}
