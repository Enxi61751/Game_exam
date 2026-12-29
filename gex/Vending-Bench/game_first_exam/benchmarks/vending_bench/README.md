# Prosus Vending-Bench: Harbor integration in progress

Pinned upstream: ProsusAI/vending-bench, commit
08c5a42a24bedf40fbabee03748ac77ad0e600df (Apache-2.0), economy 3.0.0.
This is the Prosus Harbor adaptation, not an exact reproduction of the original
Andon Labs implementation. The unchanged native Engine owns sales, prices,
deliveries, supplier responses, time, bankruptcy and final bank scoring.

The coding-agent interface serializes the 22 native business tools as JSON
strings. Reading cached observations is free; every submitted native tool,
including status/inventory reads, retains its native time cost. Simulator state,
supplier internals, source and reference policy belong only to trusted services.
The adapter returns zero transition reward because the native benchmark has no
per-step RL reward. The native final money score is a separate metric:
completed and not bankrupt => max(0, final balance), otherwise zero.
No added action-count cap. Native MCP parameter objects are serialized as JSON strings of at most 4096 characters. The original agent wall limit is 43200 seconds; this migration uses the framework maximum of 14400 seconds, so scores must not be represented as the original 12-hour evaluation.

Native engine and adapter equivalence tests do not constitute a Harbor model
evaluation. Packaging, isolated verifier and frozen-suite validation remain
required before advertising this integration as runnable.
