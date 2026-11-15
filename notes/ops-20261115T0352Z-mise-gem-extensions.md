# mise gem extensions: root cause + prevention (2026-11-15)

## Symptom

Every `architect` run printed 3×3 lines:

```
Ignoring bigdecimal-4.1.3 because its extensions are not built. Try: gem pristine bigdecimal --version 4.1.3
Ignoring io-event-1.22.3 because its extensions are not built. ...
Ignoring json-3.1.0 because its extensions are not built. ...
```

## Root cause

Two compounding facts:

1. **mise's `gem:` backend keys an install only by gem version.** It installs the
   gem + deps into an isolated `GEM_HOME` (`installs/gem-space-architect/9.9.2/libexec`)
   and the shim (`bin/architect`) pins the install-time ruby via shebang. But a gem's
   built extensions live under `extensions/<platform>/<ABI>/<flavor>/…` where the
   directory name includes the ruby **link flavor** — `4.0.0` for shared builds,
   `4.0.0-static` for static builds. The active ruby (`4.0` → 4.0.9, `ENABLE_SHARED=no`)
   is a static build; the Nov-14 install had compiled under a shared-build 4.0.x, so
   RubyGems found the specs but no matching extensions → "Ignoring".
2. **Duplicate copies.** Historical global `gem install`s left a pile of the same
   default/native gems (io-event ×7, json ×8, bigdecimal ×4) inside
   `installs/ruby/4.0.9/lib/ruby/gems/4.0.0`. Resolution picks among duplicates, so
   whether the tool works depends on which copy wins — non-deterministic across machines.

Native-ext deps of space-architect 9.9.2 are structural, not accidental:
`async` → io-event, `console` → json, `dry-types`/`dry-logic` → bigdecimal.

## Fix applied (this machine, 2026-11-15)

```
set SA ~/.local/share/mise/installs/gem-space-architect/9.9.2/libexec
for g in bigdecimal:4.1.3 io-event:1.22.3 json:3.1.0
    GEM_HOME=$SA ~/.local/share/mise/installs/ruby/4.0/bin/ruby -S gem pristine (string split : $g)[1] --version (string split : $g)[2]
end
```

`gem pristine` restores **every** matching copy across GEM_HOME+GEM_PATH (one
"Restored" line per copy — don't `tail -1` and think it only did one). Verified:
both the libexec copy and the ruby-dir copy now have bundles under
`4.0.0-static/`; `architect --version` emits zero warnings.

## Prevention

**Producer-side (space-architect and anything else we ship):**

1. *Release gate:* CI installs the built gem into an isolated `--install-dir`,
   runs the executable, and fails if stderr matches `/extensions are not built/`.
2. *Self-healing preflight:* `exe/architect` checks
   `Gem::Specification#missing_extensions?` for specs in its own GEM_HOME and
   runs `gem pristine` for them before requiring the app — turns every broken
   install into an auto-fix on first run, independent of installer.
3. *io-event fork:* publish prebuilt platform gems (rake-compiler,
   `arm64-darwin`/`x86_64-linux`/`aarch64-linux`) so consumers never compile.

**Machine-side:**

- Pin an exact ruby (`"4.0.9"`, not `"4.0"`/`latest`) in global mise config when
  using `gem:` tools — version bumps AND flavor flips (shared→static) orphan
  extensions.
- After any ruby change, re-run `mise install -f` on `gem:` tools (or pristine
  inside each libexec).
- Keep the mise ruby's own gem dir clean — don't bare `gem install` under mise
  ruby without GEM_HOME; the duplicate pile is activation roulette.
