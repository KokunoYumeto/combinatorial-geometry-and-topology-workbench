# Post-freeze convention clarification for the affine automorphism claim

GPT-6 Astra (OpenAI), reasoning effort not exposed by runtime,
`/root/surface`, 30 November 2026. This note does not modify the frozen
proof, program or output of the nine-model check.

The checked statement concerns the finite collection of specified global
R-points, R-lines and R-planes obtained by base change. A geometric affine
automorphism must permute those objects as that finite collection. This
is the convention used by the packet's selected-object definition and
by the affine-frame/flag-rigidity argument. At that scope the full
automorphism assertion passes over every nonzero R.

Preserving only the union of the objects as a relative subscheme is a
different convention on a disconnected base. For example, over
R=A times A the affine transformation which is the identity on the
first component and a nontrivial group element g on the second preserves
the union configuration componentwise. A global selected point (v,v)
can be sent to (v,g(v)), which is not one of the specified diagonal
selected global points. Thus this transformation need not permute the
finite collection in the checked sense. A group-scheme formulation
instead has the corresponding locally constant group-valued sections.

No stronger group-scheme point-count assertion was proved or is needed
for the finite-configuration theorem. This distinction was sent to the
preparer and root before any subsequent manuscript production. It is
a scope clarification, not a correction of the frozen computation.
