# Website folder presets

Choose the smallest preset that supports the required journey. Resolve the project location before you create folders. If the project exists, reuse its layout and tools. Add only the files needed for the requested change.

| Preset | Start with | Add only if needed | Generated output |
| --- | --- | --- | --- |
| Pure static | Root profile, agent guide and local builder. Put editable HTML and public assets in site/. Use the site profile scaffold. | Separate menu or contact pages, local images or fonts, and provider integration. | The local builder creates preview/ and dist/. |
| Static site generation | Framework starter, root profile and agent guide. For Astro, use src/pages/ and add shared layouts only when needed. | Content collections, shared components and static public files. | Use the framework output. For Astro static builds, use dist/. Keep review separate from release. |
| Islands | Use the framework starter and the same profile and agent guide. Put interactive components in the framework's normal component directory. | Add islands only where first-party client interaction needs them. | Use the framework output and its deployment adapter when required. |
| Server-rendered site or app | Use the framework starter, a public site profile and an agent guide. Keep routes and server code in their native locations. | Add auth, storage, background jobs or a separate service only when the workflow needs them. | Use the framework's deployment output. Keep secrets and internal records outside public files. |

For booking or ordering with an embedded provider, reuse the selected frontend preset. Add a backend only when the project owns logic that the provider does not handle.

Create files with the [site profile scaffold](site-profile.md) or the framework's initializer and existing build tools. Let the build create output folders. Use preset paths as a plan. Create optional paths when they have a use. No visual planner or exported scaffold script is required.

Show a short proposed folder tree when a meaningful choice affects ownership, deployment or maintenance. For a routine build, choose the preset and proceed. Record any important deviation in the project's agent guide.
