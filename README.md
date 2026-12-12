# Shippopotamus Gospels

Shared decisions for how our software looks, sounds and works. Start with the [task router](AGENTS.md). [Migration notes](MIGRATION.md) cover breaking changes. References are optional.

## Installation

Choose a published release with the router. From the consumer root:

```sh
git submodule add https://github.com/shippopotamuslabs/gospels.git contracts/gospel
git -C contracts/gospel fetch --tags
git -C contracts/gospel checkout --detach "${TAG:?Set TAG to the selected release}"
git add .gitmodules contracts/gospel
```

Commit the gitlink. On fresh clones and CI run `git submodule update --init --recursive`. Add to local agent instructions:

> Read `contracts/gospel/AGENTS.md` at the pin. Combine applicable routes with local contracts for product requirements, exceptions and verification commands. Do not embed shared text.

## Changes

Run `python3 check.py` here. Review by pull request, merge, then tag. Patch for compatible corrections, minor for additive routes, major for changed obligations or removed paths. Each consumer upgrades independently. [0BSD license](LICENSE).
