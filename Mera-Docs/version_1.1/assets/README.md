# Where the pictures come from

The notebooks in the folder above show these files beside their own output. Each one can be made again
with [Mera.jl](https://github.com/ManuelBehrendt/Mera.jl).

| file | shows | made by |
|---|---|---|
| `offaxis/*.gif` | a simulated galaxy while the view moves | [`06_offaxis_Projection.ipynb`](../06_offaxis_Projection.ipynb), each time it runs |
| `offaxis/*.svg`, `timeseries/pipeline.svg` | drawings, no data | |
| `clumpfind/*.png` | made-up fields with known clumps, no simulation | [`docs/make_clumpfind_figures.jl`](https://github.com/ManuelBehrendt/Mera.jl/blob/master/docs/make_clumpfind_figures.jl) |
| `timeseries/evolution.png`, `timeseries/blast_montage.png` | a blast wave, the run `timeseries_sedov3d` | [`docs/make_timeseries_figures.jl`](https://github.com/ManuelBehrendt/Mera.jl/blob/master/docs/make_timeseries_figures.jl) |
| `movie/sedov_density.gif` | the same blast wave with more outputs | `getmovie` and `savemovie`, as in [`movie.ipynb`](../movie.ipynb), September 2026 |
| `features/derived_fields.png` | the Mach number of a simulated galaxy | the calls in [`derived_fields.ipynb`](../derived_fields.ipynb), June 2026 |
| `galaxyframe/face_edge.png` | a simulated galaxy face-on and edge-on | the calls in [`galaxyframe.ipynb`](../galaxyframe.ipynb), June 2026 |
| `statistics/density_pdf.png` | how the density is distributed in a simulated galaxy | the calls in [`statistics.ipynb`](../statistics.ipynb), June 2026 |
| `TypeHierarchy.png` | the data types of Mera | [`docs/type_hierarchy.dot`](https://github.com/ManuelBehrendt/Mera.jl/blob/master/docs/type_hierarchy.dot) |

For `derived_fields.png`, `face_edge.png` and `density_pdf.png` no script was kept, only the calls in the
notebooks.

Each movie in `offaxis` has a record beside it, for example `pan_movie.gif.meta.json`: the snapshot it shows, the
versions of Mera, Julia and all packages, and a checksum of the file. In Julia, `readsidecar("pan_movie.gif")`
prints the record and checks that the movie is unchanged. See
[Sharing Results & Sidecars](https://manuelbehrendt.github.io/Mera.jl/stable/export_sidecars/).
