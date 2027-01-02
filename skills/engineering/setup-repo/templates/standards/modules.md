<!-- setup-repo v<version> -->
# Modules

## Scope and authority

Apply this standard when adding code, moving it, splitting a file or function, or importing from another folder. It turns the deep modules of [Software design philosophy](software-design-philosophy.md) into a folder layout that lint can enforce. That standard governs how to design an interface; this one governs where code lives and who may import it.

## Anatomy

A module is a folder that owns one concept:

```text
<module>/
  index.ts    the interface: the only file code outside may import
  lib/        the implementation: private to the module
  tests/      tests of what index.ts exposes
  README.md   only when the module needs more explanation than the header of index.ts
```

- **`index.ts`** opens with a short comment that says what the module does and what callers must know: errors thrown, side effects, where it may run. Below it, only named re-exports from `lib/`. Export what a caller uses today; every export is a promise.
- **`lib/`** imports other modules through their `index.ts`, and its own files directly.
- **`tests/`** import `../index.ts`. Reach into `lib/` only for logic that is too costly to exercise through the interface, such as a parser with many cases.
- **`README.md`** holds what a one-paragraph comment can't: a protocol, a file format, a lifecycle with several steps.

Program entries (`main.ts`, a CLI) stay outside modules: they wire modules together and nothing imports them.

A module with real business rules can divide its `lib/` into `domain/`, `application/` and `adapters/`.

## Choosing modules

A folder earns an `index.ts` when it hides something worth hiding: a storage layout, a protocol, a library, an interaction. Judge it by the interface: if describing the module takes as long as reading it, it is **shallow**, so merge it into its caller.

- Name a module after its concept (`review`, `backup`), so its place in the tree says what it owns.
- Keep a helper in the `lib/` of its only user. Move it to its own module at the second one.
- When two modules import each other, the shared concept is missing or on the wrong side. Move it to the one that owns it, or to a third that both import.

## Layers

Modules sit in top-level folders, one per layer, so that a path tells where code runs and what it may know:

| Layer | Holds | May import |
| --- | --- | --- |
| `shared/` | What both sides agree on: types, labels, pure rules | Only itself |
| `server/` | Business behavior, persistence, integrations, the HTTP API | `shared/` |
| `client/api/` | The client's only way to the server | `shared/` |
| `client/ui/` | Reusable components that know nothing about the product | Only itself |
| `client/features/` | Screens and product components, one module per feature | `client/api/`, `client/ui/`, `shared/`, other features |
| `client/routes/` | Routes or pages in the layout the framework requires, which render features | Everything in `client/`, `shared/` |

Adapt the names to the framework and drop the layers the project lacks. A component belongs in `ui/` when it would make sense in another product; once it names a product concept, it belongs to a feature.

## Function limits

Functions stay within 60 lines, 15 of cognitive complexity and 4 parameters. Going over is a prompt to look for the concept hiding inside: a hook, a component, a step with a name. Extract the piece that can be understood by itself. When a split leaves two halves that must be read together, undo it and look for another seam.

Past 4 parameters, pass an object. When the same fields travel together through several functions, they are a type.

## Verification

- Lint rejects imports of another module's `lib/`, imports against the layer table, and functions over the limits. A suppression states why the rule is wrong there.
- An unused-exports check rejects any export, from `index.ts` or from a file in `lib/`, that nothing imports, and any file nothing reaches. Tests count as importers. When something outside the import graph loads a file (a CLI, a code generator), declare it in the checker's config instead of keeping an export for it.
- Every module folder has an `index.ts` whose header explains it without naming its implementation.
- Tests keep passing when files inside `lib/` are renamed or merged.
