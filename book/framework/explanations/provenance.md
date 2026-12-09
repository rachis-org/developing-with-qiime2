(provenance-explanation)=
# Decentralized retrospective provenance tracking

[`rachis`](https://rachis.org) provides automatic, integrated, and decentralized tracking of analysis metadata, including information about the host system, the computing environment, Actions performed, parameters passed, primary sources cited, and more {cite}`Keefe2023-oy`.
We describe all of this information about *how an analysis was performed to produce a result* as the result's **provenance**.

The notion of a [`rachis`](https://news.rachis.org/en/latest/glossary/#term-rachis) {term}`Result` is central here.
Whenever an {term}`Action` is performed on some data with `rachis`, the framework captures relevant metadata about the action and environment in a {term}`Result` object, which is backed by an {term}`Archive`.
If that Result is saved as a `.qza` or `.qzv`, the captured provenance data persists within that zip archive.
[](provenance-goes-in-provenance) contains a detailed discussion of the file structure which holds provenance metadata.

This is a **decentralized** approach to provenance capture: every `rachis` Result's provenance is packaged with the Result itself.
This prevents disassociation of a Result with its provenance, for example when a simpler analysis outcome (e.g., a `.png` file containing a graph) is emailed to a colleague.
It also prevents accidental mis-association of a Result with the wrong provenance, or with inaccurate or outdated provenance records.
For example, with *centralized approaches to provenance tracking*, like saving scripts or computational notebooks, those records may be updated.
If a result was generated prior to a script update, and the result is inadvertantly not updated, a subsequent user or viewer of that result may have inaccurate information about how it was created.
In contrast, the provenance captured within a `rachis` Archive will always describe the way that Archive was actually created.

`rachis`'s approach is also a form of **retrospective** provenance capture.
With a *prospective* provenance capture approach, a script, work plan, or computational notebook are used to document what will be done.
Referring to the example from the previous paragraph, if the script is updated but not run to recreate a result of interest (e.g., because an older version of the result was already shared with a colleague, and they forget to download the new version) the script won't accurately represent the provenance of that result, and it will be hard or impossible to discover that.
Retrospective provenance, on the other hand, is captured when the result is generated, and therefore documents what *actually occurred*, supporting a more reliable recording of an analysis.

```{note}
*When and if* `Results` are saved as `.qza` or `.qzv` ZIP archives is dependent on the interface that is being used to run `rachis`.
For example, results are saved automatically by [rachis-cli](https://news.rachis.org/en/latest/glossary/#term-rachis-cli) (`rachis`'s command line interface) every time a user runs a command.
Results must be saved manually by users of the [Python 3 API](https://use.rachis.org/en/latest/tutorials/python-3-api/), if they want a `.qza` or `.qzv` ZIP archives (but importantly, provenance will be complete even if some intermediate results are not saved).
This allows API users to reduce I/O, and keeps things simpler for CLI users.
```

## Why Capture Provenance Data?

`rachis`'s provenance capture gives users, developers, support teams, manuscript reviewers, and research consummers valuable tools for documentation, study validation and reproduction, analysis transparancy, software maintenance and repair, and technical support.

Among the benefits of this model are:

- Analyses are fully reproducible.
- Analyses self-document, reducing the reliance on the (possibly incomplete or incomprehensible) notes of the individual who ran the analysis.
  For example, q2view produces directed provenance graphs, [like this one](https://view.rachis.org/provenance/?src=https%3A%2F%2Fgut-to-soil-tutorial.readthedocs.io%2Fen%2F2026.10%2Fdata%2Fgut-to-soil%2Fasv-table.qzv), that allow any consummer of that result to understand exactly how it was created.
- `rachis` Artifacts bring their citations with them.
- Methods-section text could theoretically be generated from a collection of `rachis` Artifacts. (If you're interested in contributing that functionality, please feel free to get in touch - large language models (LLMs) should make this easier than ever!)
- Analyses are automatically replay-able {cite}`Keefe2023-oy`, meaning that you can generate new code from existing results.
- In the unlikely event of a data integrity bug, problematic combinations of hardware, environment, `Action`s, and parameters can be investigated effectively by users, developers, or technical support providers.
  Impacted results can be programatically identified, and could be programatically correctable in some cases.
- By capturing provenance metadata at the level of Actions and Results, `rachis` provenance is both host- and interface-agnostic.
  In other words, a `rachis` analysis can be performed across various host systems, using whatever interfaces the user prefers, without compromising the validity of the analysis or the provenance. The `Result` of every step in the analysis contains its own unique history.

## What Provenance Data is Captured?

In order to focus on provenance data, we will consider a relatively simple example `rachis` Archive structure, with limited non-provenance content.
In {numref}`whole-archive` the outer {term}`UUID` directory of this {term}`Artifact` holds the data it produced in a `data` directory (see [](data-goes-in-data)), and a few "clerical" files (see [](archive-anatomy)).
Here we focus on the `provenance/` directory.

````{margin}
```{note}
Importantly, the *data* from the parent Results are not included in the current Result's provenance: only their provenance *metadata*.
Including their data would result in massive file sizes and duplication of data.
```
````

```{figure} ../images/whole-archive.svg
:name: whole-archive
:alt: Simplified representation of the files within one Archive, emphasizing how an Archive holds provenance for an arbitrary number of Actions.

Simplified representation of the files within one Archive.
```


In {numref}`whole-archive`, we use a blue "multiple-files" icon to represent the collection of provenance data associated with one single `rachis` action.
When this icon appears directly within `provenance/` the files describe the "current" {term}`Result`.
All remaining icons appear within the `artifacts/` subdirectory.
These file collections describe all "parent" Results used in the creation of the current Result, and are housed in directories named with their respective UUIDs.

```{figure} ../images/provenance-files.svg
:name: provenance-files
:alt: A detail indicating how we abbreviate one action's provenance records with a single "multiple-files" icon.

A detail indicating how we abbreviate one action's provenance records in {numref}`whole-archive`.
```

With the exception of the current Result (whose provenance lives in `provenance/`, every Action is captured in a directory titled with the Action's {term}`UUID` {numref}`provenance-files`.


That directory contains:
- `VERSION` (see [](identifying-an-archive))
- `metadata.yaml` (see [](metadata-yaml))
- `citations.bib`: All citations related to the run Action, in [bibtex format](https://www.bibtex.com/g/bibtex-format/).
  (This includes "passthrough" citations like those registered to transformers, regardless of the plugin where they are registered.)
- `action/action.yaml`: A YAML description of the Action and its environment (i.e., the stuff we care most about).
- `action/metadata.tsv` or other data files (optional): Data captured to provide additional Action context.
- `conda-env.yaml`: The packages in the conda environment where the Action was run (see [](archive-version-7)).

### The `action.yaml` file

Here we'll do a deep dive into the contents of a sample Visualization's `action.yaml`.
The `action.yaml` files are broken into three top-level sections, in this order:
- `execution`: the Execution ID and runtime of the Action that created this Result
- `action`: Action type, plugin, action, inputs, parameters, etc.
- `environment`: a description of the system and the Python environment where this action was executed

The sample Visualization we're referring to can be viewed [here](https://view.rachis.org/provenance/?src=https%3A%2F%2Fgut-to-soil-tutorial.readthedocs.io%2Fen%2F2026.10%2Fdata%2Fgut-to-soil%2Fasv-table.qzv).
That link will open directly to the *Provenance* tab where you can click on the bottom square in that provenance graph (not the circle within the square!) to cross-reference the information provided here.

#### The `execution` block

High-level information about this action and its run time.

```yaml
execution:
    uuid: a6e6a0f8-76b1-4726-a7bb-e36e1b77bef2
    runtime:
        start: 2026-11-24T13:01:21.663810+00:00
        end: 2026-11-24T13:01:22.203168+00:00
        duration: 539358 microseconds
    execution_context:
        type: synchronous
```

- Datetimes are formatted as [ISO 8601 timestamps](https://docs.python.org/3/library/datetime.html#datetime.datetime.isoformat).
- The `uuid` field captured here is a UUID V4 representing this *Execution*, and *not the Result* it produced.
- `execution_context` describes how the Action was executed: synchronously, asynchronously, or in parallel using Parsl (see [](archive-version-6)).

(unique-ids)=
```{admonition} Unique IDs
:class: note

There are many elements of provenance that require unique IDs, to help us keep track of different aspects of an analysis.
Archive provenance has separate Result and Execution IDs (the UUIDs in `metadata.yaml` and `action.yaml` respectively).
This allows us to manage the common case where one Action produces multiple Results.

Artifacts produced by `rachis` Pipelines have an additional `alias-of` UUID, allowing interfaces to display provenance in terms of Pipelines (rather than displaying all of the pipeline's "nested" inner Actions).
This enables a view of provenance that better reflects the user experience of pipelines, displaying them as single blocks, rather than as the full chain of inner Actions which the user generally does not specify directly.

Terminal pipeline Results are redundant "aliases" of "real" Results nested within the pipeline.
The `alias-of` UUID in the terminal/"alias" Result points to this "real" inner result.
Further details are provided in [](pipeline-provenance).

The `asv-table.qzv` described here has three different IDs:

- The Result UUID, in `metadata.yaml`, which is unique to this Result.
- The Execution UUID, in `action.yaml`'s `execution` block, which is unique to this Action's current execution, and present in all Archives produced during this Actions's current execution.
  All Results from a given run of an `Action` (`feature-table summarize`, in our current example) share this ID.
- The `alias-of` UUID, in `action.yaml`'s `action` block, which is the Result UUID of the "inner" Visualization created during a `Pipeline` execution that is aliased by this Result.
  (Remember that a {term}`Pipeline` is a type of {term}`Action`.)

We chose to use [v4 UUIDs](https://docs.python.org/3/library/uuid.html) for our unique IDs,
but there is nothing special about them that couldn't be handled by a different unique identifier scheme.
They're just IDs.
```

(action-block)=
#### The `action` block

Details about the action, including action and plugin names, inputs and parameters

```yaml
action:
    type: pipeline
    plugin: !ref 'environment:plugins:feature-table'
    action: summarize
    inputs:
    -   table: 7d516e07-98e0-4b54-9ad2-b9a4feaeae3b
    parameters:
    -   metadata: !metadata 'metadata.tsv'
    output-name: summary
    alias-of: eb501b16-3580-4aab-ba25-402ae8303691
```

- The `type` field describes the *type of the Action*: a {term}`Method`, {term}`Visualizer`, or {term}`Pipeline`.
- The `plugin` field describes the plugin which registered the Action, details about which can be found in `action.yaml`'s `environment:plugins` section.
  `!ref` is a custom YAML tag defined [here](https://github.com/rachis-org/rachis/blob/6d8932eda130d4a9356f977fece2e252c135d0b9/qiime2/core/archive/provenance.py#L84).
  Generally, these custom tags provide a way to express a structure not easily described by basic YAML.
- `inputs` lists the registered names of all {term}`inputs<Input>` to the Action, as well as the UUIDs of the passed inputs.
  Note the distinction between inputs and parameters.
- `parameters` lists registered parameter names, and the user-passed (or selected default) values.
- `output-name` is the name assigned to this Action's output *at registration*, which can be useful when determining which of an Action's multiple outputs a file represents.
  (This does not capture the user-passed filename, because file names are interface specific and may not always be relevent - for example, when using the Python API, files may not exist for inputs at the time of action execution.)
- `alias-of` is an optional field, present if the Action is the terminal result of a `rachis` {term}`Pipeline`.
  This value is the UUID of the "inner" result which this pipeline result aliases.

#### The `environment` block

The environment block is a description of the computing environment in which this Action was run.
It is not uncommon for `rachis` analyses to be run through multiple user interfaces, on multiple systems.
For this reason, per-Action logging of system characteristics is useful.

- `platform`: The operating system and version used to run the Action.
   For virtual machines (VMs), this is the client Operating System.
- `python`: python version details, as captured by `sys.version`.
- `framework`: Details about the `rachis` version used to perform this Action.
- `plugin`: The `rachis` plugin, its version, and registered source web site.
- `python-packages`: Package names and version numbers for all packages installed in the active Python environment, as collected by [importlib.metadata](https://docs.python.org/3/library/importlib.metadata.html#distributions).

```{note}
The environment block captures only Python packages.
Every package in the conda environment, regardless of language, is captured in the `conda-env.yaml` file in the same provenance directory (see [](archive-version-7)).
```

```yaml
environment:
    platform: Linux-7.0.0-1020-azure-x86_64-with-glibc2.43
    python: |-
        3.12.16 (main, Oct 26 2026, 11:37:43) [GCC 15.3.0]
    framework:
        version: 2026.10.1
        website: https://qiime2.org
        citations:
        - !cite 'framework|rachis:2026.10.1|0'
    plugins:
        feature-table:
            version: 2026.10.0
            website: https://github.com/qiime2/q2-feature-table
    python-packages:
        altair: 6.3.0
        annotated-doc: 0.0.5

        ...

        q2-alignment: 2026.10.0
        q2-boots: 2026.10.0
        q2-composition: 2026.10.0

        ...

        zlib-ng: 1.0.0
```

(pipeline-provenance)=
### Pipeline Provenance

As discussed in [the Unique IDs note above](unique-ids), {term}`Pipeline` provenance is more complex than the provenance of other Actions.
Most Pipelines wrap one or more {term}`Methods<Method>` or {term}`Visualizers<Visualizer>`.
Pipeline users are often concerned primarily with ease of use and interpretation, rather than the fine-grained details of the Actions "nested" within the Pipeline.
With this in mind, provenance viewing interfaces may choose to abstract away nested Actions, displaying only the Pipeline used to run those Actions.

[rachis-view](https://news.rachis.org/en/latest/glossary/#term-rachis-view) works in this way, and the simple graph shown in our [provenance example](https://view.rachis.org/provenance/?src=https%3A%2F%2Fgut-to-soil-tutorial.readthedocs.io%2Fen%2F2026.10%2Fdata%2Fgut-to-soil%2Fasv-table.qzv) is the result of hiding one nested Action, `_summarize`, from view behind the `summarize` pipeline that runs it.
The graph shows four of the five captured Results, all of them created by Actions that were run directly rather than inside a pipeline.
Because the bottom one is a pipeline, this view simply but completely represents the provenance of the Archive being viewed.

This is possible because `rachis` captures redundant "terminal" pipeline outputs that alias the "real" pipeline outputs nested in provenance.
These terminal outputs are of the same {term}`artifact class` as the Results they alias, but capture provenance details at the scope of the Pipeline, rather than at the scope of the Method or Visualizer they alias.

#### Pipeline provenance example

This Artifact's root-level `metadata.yaml`, which can be accessed by clicking the circle within the bottom box of our [example provenance DAG](https://view.rachis.org/provenance/?src=https%3A%2F%2Fgut-to-soil-tutorial.readthedocs.io%2Fen%2F2026.10%2Fdata%2Fgut-to-soil%2Fasv-table.qzv), tells us it's a Visualization:

```yaml
uuid: 1be4fe0a-e33d-49d6-a9c1-e2338985e1fb
type: Visualization
format: null
data-size: 1.2 MiB
```

Next, clicking on the box (rather than the circle within the box) lets us view the `action.yaml` contents.
The root-level `action.yaml` file tells us that this is the (terminal) result of a Pipeline (and not of a Visualizer).
The `inputs` are the UUIDs passed by the user to the Pipeline.
The `parameters`, too, are linked to the Pipeline, and not to the nested Visualizer.
Finally, we see the `alias-of` key, whose value is the UUID of the nested "real" Visualization aliased by this terminal output.

```yaml
action:
    type: pipeline
    plugin: !ref 'environment:plugins:feature-table'
    action: summarize
    inputs:
    -   table: 7d516e07-98e0-4b54-9ad2-b9a4feaeae3b
    parameters:
    -   metadata: !metadata 'metadata.tsv'
    output-name: summary
    alias-of: eb501b16-3580-4aab-ba25-402ae8303691
```

If we were to extract this `.qzv` (e.g., by opening it with an unzip utility), we could use this `alias-of` UUID to drill down into `provenance/artifacts/eb501.../` to find the `action.yaml` of the aliased Visualization.
There, the action type would be a `visualizer`, and the `inputs` and `parameters` would be those passed to the *Visualizer* within the Pipeline.
Notably, the Visualizer node shown below is not visible in the provenance graph linked above, because it is neither an input to nor a terminal output from the containing `Pipeline`; its `table` input is visible only because the same table is the Pipeline's input.


```yaml
action:
    type: visualizer
    plugin: !ref 'environment:plugins:feature-table'
    action: _summarize
    inputs:
    -   table: 7d516e07-98e0-4b54-9ad2-b9a4feaeae3b
    parameters:
    -   sample_metadata: !metadata 'sample_metadata.tsv'
    output-name: visualization
```

#### Pipeline provenance take-aways

- All Results used in producing an Archive are captured in that Archive's provenance, including "inner" pipeline results.
  Each Result has its own normal provenance directory.
- "Terminal" pipeline outputs are aliases, mirroring inner Actions.
- Different terminal outputs from the same pipeline will (generally) have different alias-of's, *because they are aliasing different inner nodes*.
  For example, the Visualization from `summarize` aliases the Visualization created by `_summarize`, while its sample and feature frequency tables alias the tables created by `tabulate_sample_frequencies` and `tabulate_feature_frequencies`, and these inner Results have different UUIDs.
- Pipelines may wrap pipelines, so an arbitrary number of levels of nesting and aliasing are possible.
  Tools that aim to work with nested provenance will likely have to traverse from the terminal node.
  The traversal algorithm is discussed [here](https://github.com/qiime2/dev-docs/pull/44#discussion_r673329452). (Want to port that content over? Get in touch!).
- Inner "nested" pipeline Results are normal Results, and may be used as inputs to other nested Actions, or may be aliased by terminal pipeline results.
  The only "special" thing happening with pipelines is the aliasing of terminal pipeline Results.