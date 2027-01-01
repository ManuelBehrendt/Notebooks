# Notebooks

Jupyter notebooks, talks and hands-on material by Manuel Behrendt.

## MERA documentation notebooks

[Mera.jl](https://github.com/ManuelBehrendt/Mera.jl) is a Julia package for analysing AMR and
particle data from astrophysical simulations.

### → [Mera-Docs/version_1.1](https://github.com/ManuelBehrendt/Notebooks/tree/master/Mera-Docs/version_1.1)

**These notebooks are the source of the documentation.** Every generated page on the
[Mera documentation site](https://manuelbehrendt.github.io/Mera.jl/stable/) is produced from the
notebook of the same name, so the notebook is the thing to read, edit and run. Each of these is
stored with its outputs, so you can read one on GitHub without running anything.

They work through first inspection of a simulation, loading and selecting data, subregions,
calculations and derived fields, masking and filtering, projections including off-axis, profiles and
phase diagrams, radiative transfer, cosmology, star formation, clump finding, provenance and
reproducibility, covering hydro, particles, gravity, clumps, sinks and RT data.

To run one against your own simulation, change the path and the output number at the top. To run it
against data you can download, use Mera's `download_testdata()`.

The packages to run them with are listed in
[`environment/`](https://github.com/ManuelBehrendt/Notebooks/tree/master/Mera-Docs/version_1.1/environment)
(Julia 1.13.5, Mera 1.17.0). To use exactly these versions, start a notebook with
`using Pkg; Pkg.activate("environment"); Pkg.instantiate()`. The notebooks 40 to 47 read the output of
other codes with the `multicode` branch of Mera, and
[`environment_multicode/`](https://github.com/ManuelBehrendt/Notebooks/tree/master/Mera-Docs/version_1.1/environment_multicode)
lists their packages. All notebooks ran with these lists without errors, `06_offaxis_Projection` and `switching_to_mera`
with one thread only: these two need about 40 GB of memory.

Each notebook names the version of Mera that made its stored outputs: 1.16.0 for `derived_fields`,
`15_multi_Profiles_Phase` and `julia_for_simulation_analysis`, 1.15.0 for `07_multi_Mera_Files`, 1.14.0 for
`03_hydro_Get_Subregions` and `03_gravity_Get_Subregions`, 1.13.0 for all others. The older package lists are kept in
the history: `environment/` for
[1.16.0](https://github.com/ManuelBehrendt/Notebooks/tree/343c29bc94ec5d2762dcfcea5a20161a7954df09/Mera-Docs/version_1.1/environment), for
[1.15.0](https://github.com/ManuelBehrendt/Notebooks/tree/29670006d3ddec50e2e82c098aa6972e35b4b442/Mera-Docs/version_1.1/environment), for
[1.14.0](https://github.com/ManuelBehrendt/Notebooks/tree/9e2d0dd3bcf998c1e9da472f934440498c2ce0a6/Mera-Docs/version_1.1/environment) and for
[1.13.0](https://github.com/ManuelBehrendt/Notebooks/tree/63929f8350667b4c5bceadf7d86e56e70d400b16/Mera-Docs/version_1.1/environment).

Inside that folder:

| | |
|---|---|
| [`gallery/`](https://github.com/ManuelBehrendt/Notebooks/tree/master/Mera-Docs/version_1.1/gallery) | complete workflows, each in its own numbered folder with the environment it ran in, so a result can be reproduced rather than just described. Contributions welcome: see the folder's README and `TEMPLATE/`. |
| [`examples/`](https://github.com/ManuelBehrendt/Notebooks/tree/master/Mera-Docs/version_1.1/examples) | exporting and importing data, and loading from existing outputs |
| [`paraview/`](https://github.com/ManuelBehrendt/Notebooks/tree/master/Mera-Docs/version_1.1/paraview) | taking Mera output into ParaView for 3D rendering |

## License and citation

The code is under the MIT license, like Mera itself. The texts, figures and movies are under
[CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/): anyone may reuse them, with credit. The talks
below are not covered. The details are in
[`LICENSE`](https://github.com/ManuelBehrendt/Notebooks/blob/master/LICENSE).

If you use a notebook or a picture in your work, please cite it: GitHub shows the entry under "Cite this
repository", from [`CITATION.cff`](https://github.com/ManuelBehrendt/Notebooks/blob/master/CITATION.cff).
Please cite [Mera.jl](https://doi.org/10.5281/zenodo.3675254) as well.

## Talks and hands-on sessions

* [RAMSES 2023 MERA hands-on session in Oxford](https://github.com/ManuelBehrendt/RUM2023)
* [RAMSES 2023 MERA presentation in Oxford](https://github.com/ManuelBehrendt/Notebooks/blob/master/RUM2023/RUM2023.pdf)
* [USM/LMU Code-Coffee 06/02/2020, Munich: Tmux, terminal multiplexer](https://github.com/ManuelBehrendt/Notebooks/tree/master/USMCodeCoffee/2020_06_02-Tmux)
* [CAST group retreat 01/10/2019, Prien am Chiemsee: MERA status update](https://github.com/ManuelBehrendt/Notebooks/blob/master/CAST_Retreat2019/MERA_Status_CASTretreat2019.pdf)
* [USM/LMU Code-Coffee 12/02/2019, Munich: Julia, a fresh approach to scientific computing](https://github.com/ManuelBehrendt/Notebooks/blob/master/USMCodeCoffee/2019_02_12-Julia.pdf)
* [RAMSES Hackathon 2018, Lyon: MERA preview, post processing in Julia](https://github.com/ManuelBehrendt/Notebooks/blob/master/RUM2018/RUM2018_presentation.ipynb)
