# Examples for ambiguous documentation changes

These examples are hypothetical. Use the target product's documented values
and evidence.

## Duplicate rules with different wording

The README calls a token optional and the upload guide calls it required.
Help output shows the token is required for uploads to a private destination.
Put that condition in the upload guide and route to it before the command.
Keep the setup summary accurate for readers using public destinations.

## Documented and observed units differ

The README specifies milliseconds and a current sample contains values labeled
in seconds. Identify the documents, evidence, and version in question. Mark the
affected interpretation as unresolved until the product owner confirms which
contract applies. Continue with supported setup and navigation changes.

## Missing evidence for an optional operation

A distribution documents report inspection but mentions export without showing
its accepted inputs. Shorten and clarify the inspection path using the README,
help output, and example report. Mark the export inputs as unverified. Request
export evidence only if it is needed to complete the requested work.

## Small guide with one task

A compact README explains how to inspect a report and interpret each status.
A duplicated checklist in another maintained guide sends readers to outdated
status descriptions. Keep inspection and interpretation together in the README
and replace the duplicate with a direct link.
