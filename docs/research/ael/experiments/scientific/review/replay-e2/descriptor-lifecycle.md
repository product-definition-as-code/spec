# Authored lifecycle LC-A

{
  "subject": "TERM-A",
  "states": [
    {
      "id": "OPEN",
      "title": "Open",
      "initial": true
    },
    {
      "id": "DONE",
      "title": "Done",
      "terminal": true
    }
  ],
  "transitions": [
    {
      "id": "FINISH",
      "title": "Finish",
      "from": [
        "OPEN"
      ],
      "to": "DONE",
      "trigger": "The actor finishes",
      "initiated-by": [
        "ACT-A"
      ],
      "governed-by": [
        "BR-A"
      ],
      "realized-by": [
        "UC-A"
      ]
    }
  ]
}

# Existing core authoring reference

| Field | Required | Type | Allowed values | Notes |
| --- | --- | --- | --- | --- |
| `id` | yes | string | `^LC-[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `type` | yes | const | `domain-lifecycle` |  |
| `title` | yes | string |  | Must not be empty. |
| `status` | yes | enum | `draft`, `active`, `deprecated`, `retired` | Lifecycle of a product artifact. |
| `subject` | yes | string | `^TERM-[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `states` | yes | array of object |  | At least one entry. |
| `states[].id` | yes | string | `^[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `states[].title` | yes | string |  | Must not be empty. |
| `states[].initial` | no | boolean |  |  |
| `states[].terminal` | no | boolean |  |  |
| `transitions` | yes | array of object |  |  |
| `transitions[].id` | yes | string | `^[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `transitions[].title` | yes | string |  | Must not be empty. |
| `transitions[].from` | yes | array of string |  | At least one entry. |
| `transitions[].from[]` | yes | string | `^[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `transitions[].to` | yes | string | `^[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `transitions[].trigger` | yes | string |  | Must not be empty. |
| `transitions[].initiated-by` | no | array of string |  |  |
| `transitions[].initiated-by[]` | yes | string | `^ACT-[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `transitions[].governed-by` | no | array of string |  |  |
| `transitions[].governed-by[]` | yes | string | `^BR-[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `transitions[].realized-by` | no | array of string |  |  |
| `transitions[].realized-by[]` | yes | string | `^UC-[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `uses-terms` | no | array of string |  |  |
| `uses-terms[]` | yes | string | `^TERM-[A-Z0-9]+(-[A-Z0-9]+)*$` |  |
| `provenance` | no | object |  | Evidence behind recovered knowledge. Set on recovered (brownfield) artifacts only. |
| `provenance.source` | yes | string |  | Where the knowledge came from: a file path, a URL, a ticket reference, or 'interview: <person>'. Must not be empty. |
| `provenance.confidence` | yes | enum | `high`, `medium`, `low` | high: read directly from a specification scenario or a test. medium: inferred from structured prose. low: inferred from indirect evidence such as a variable name. |
| `provenance.recovered-from` | no | enum | `observation`, `inference`, `interview`, `documentation` | How the knowledge was recovered from the evidence. |
