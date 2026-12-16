To determine if a piece of information would be made into an OKF or it should be part of an existing one, you should answer the following:

- Will this matter to future tasks?
- Is it likely to remain true beyond this task?
- Would it be costly or difficult to rediscover?
- Is it non-obvious from the code?
- Could forgetting it cause incorrect behavior?
- Does it apply across multiple files, components, or workflows?
- Is it a business rule, invariant, constraint, exception, dependency, data semantic, failure mode, or design decision?
- Does an existing OKF concept already own this knowledge?
    - If so, would this materially improve that concept?
    - If not, can the knowledge be expressed as a coherent named concept?
- Would another agent reasonably search for that concept directly?
- Would burying it somewhere else make it difficult to discover?