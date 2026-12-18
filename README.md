# ClauseDelta

Align revised contract clauses and flag changes to deadlines and monetary terms.

A global assignment maximizes character TF-IDF similarity across reordered clauses. Pairs below 0.3 are treated as additions and removals. Numeric changes are highlighted separately. The optional LLM drafts review questions. Split or merged clauses can defeat one-to-one alignment. This is a review aid, with no legal interpretation implied.

## Run locally

Use Python 3.12 in a virtual environment. The default run uses the included synthetic fixture.

```sh
python -m pip install -r requirements.txt
python main.py
python -m unittest -v
```

Copy [sample.json](sample.json) to `private-input.json`, edit the values and run `python main.py private-input.json`. Keep sensitive records out of version control.

## Local inference

With Ollama running and a model installed, run `python main.py sample.json --model llama3.1:8b`. This sends input to the local Ollama endpoint. Review generated content before use. The default run and CI need no model.

## Example result

~~~json
{
  "changed": [
    {
      "before": "Supplier must retain logs for 12 months.",
      "after": "Supplier must retain logs for 24 months.",
      "numbers_changed": true
    }
  ],
  "removed": [
    "Travel is reimbursed."
  ],
  "added": [
    "Provide quarterly training."
  ]
}
~~~

See [one local Llama 3.1 8B run](model-example.json) on the same synthetic input. Generated keys and values can vary. This small example demonstrates behavior and cannot establish general accuracy.
