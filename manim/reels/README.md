# Reel Manim cho khoá Giải tích 1 và 2 (1080x1920, 30 fps, nền tối)

Nguồn của các mục `### Video ngắn` trong bài học. Video nằm ở `public/videos/reels/<slug>_vi.mp4`.
Chỉ render trên máy dựng của Linh (môi trường `~/teaching/.venv-manim`, Manim CE). Máy không có
`dvisvgm`/LaTeX nên mọi chữ dùng `Text` với Arial, không dùng `MathTex`.

- `common.py`: cấu hình khung hình, màu, các hàm chú thích (từ `skills/course-manim-reel`).
- `fx_glow.py`: bút phát sáng, vệt sao chổi, chớp đồng bộ, bảng màu phổ (bản sao từ `topology-self-learning`).
- Reel về mặt, đường mức, tích phân mặt (chương 10–15) cần lớp 3D tự chiếu `fx3d.py` của khoá Tô-pô.
  Chép sang khi bắt đầu làm các reel đó.
- Danh sách reel dự kiến: xem `PLAN.md`. Mỗi reel có `vo_scripts_<tên>.py` (6–10 đoạn lời dẫn).


## Lồng tiếng (`vo/`, từ template)
Pipeline giống khoá Toán rời rạc: `vo/narration.py` chứa lời dẫn (`REELS`), `python vo/reel_vo.py probe|plan|mux <tên>`,
`vo/gm.sh <tên>` (Gemini, thoát 9 khi hết hạn mức), `vo/freeze.py`, `vo/shift_beats.py`, `vo/run_reel.sh`.
Khoá API ở `~/.config/gemini/tts.env` trên máy dựng: không in, không commit. Chi tiết: README của `course-self-learning-template/manim/reels`.

| file | Scene | video | bài |
|---|---|---|---|
| `unit_circle_trig.py` | `UnitCircleTrig` | `unit-circle-trig.mp4` (3:01, không lời) | 00_03 |
| `epsilon_delta_game.py` | `EpsilonDeltaGame` | `epsilon-delta-game.mp4` (3:32, có giọng đọc Việt) | 01_02 |

Dựng nhanh trên sg1 (12 nhân): `render_chunks.sh` dựng song song theo đoạn hoạt cảnh (`manim -n`) rồi nối không mã hoá lại;
ranh giới lấy từ log một bản nháp: `python3 chunk_bounds.py nhap.log 6`. Nén: `BLOOM_VF`, `-crf 24 -preset medium`.
| `secant_to_tangent.py` | `SecantToTangent` | `secant-to-tangent.mp4` (3:11, không lời) | 02_01 |
| `newton_method.py` | `NewtonMethod` | `newton-method.mp4` (3:11, không lời) | 03_05 |
| `riemann_sums.py` | `RiemannSums` | `riemann-sums.mp4` (3:08, không lời) | 04_01 |
| `gabriel_horn.py` | `GabrielHorn` | `gabriel-horn.mp4` (3:12, không lời) | 05_05 |
| `solids_of_revolution.py` | `SolidsOfRevolution` | `solids-of-revolution.mp4` (3:03, không lời) | 06_01 |
| `harmonic_stacking.py` | `HarmonicStacking` | `harmonic-stacking.mp4` (3:05, không lời) | 07_02 |
| `taylor_hugs_sine.py` | `TaylorHugsSine` | `taylor-hugs-sine.mp4` (3:08, không lời) | 08_03 |
| `polar_grid_warp.py` | `PolarGridWarp` | `polar-grid-warp.mp4` (3:10, không lời) | 09_04 |
| `surface_and_level_curves.py` | `SurfaceAndLevelCurves` | `surface-and-level-curves.mp4` (3:06, không lời) | 10_01 |
| `gradient_steepest_ascent.py` | `GradientSteepestAscent` | `gradient-steepest-ascent.mp4` (3:03, không lời) | 11_02 |
| `gradient_ascent_mountain_3d.py` | `GradientAscentMountain3D` | `gradient-ascent-mountain-3d.mp4` (3:20, không lời, núi 3D có đổ bóng) | 11_02 |
| `lagrange_tangent_contours.py` | `LagrangeTangentContours` | `lagrange-tangent-contours.mp4` (3:05, không lời) | 12_03 |
| `field_flow_div_curl.py` | `FieldFlowDivCurl` | `field-flow-div-curl.mp4` (3:04, không lời) | 14_01 |
| `curl_circulation_square.py` | `CurlCirculationSquare` | `curl-circulation-square.mp4` (vi, 3:05, có lời), `curl-circulation-square-en.mp4` (en, 2:19, không lời) | 14_01 |
| `stokes_soap_film.py` | `StokesSoapFilm` | `stokes-soap-film.mp4` (3:04, không lời) | 15_04 |
| `jacobian_area_scaling.py` | `JacobianAreaScaling` | `jacobian-area-scaling.mp4` (3:01, không lời) | 13_03 |
| `why_sin_prime_is_cos.py` | `WhySinPrimeIsCos` | `why-sin-prime-is-cos.mp4` (3:11, không lời) | 02_02 |
| `optimal_can.py` | `OptimalCan` | `optimal-can.mp4` (3:12, không lời) | 03_04 |
| `mean_value_theorem.py` | `MeanValueTheorem` | `mean-value-theorem.mp4` (3:05, không lời) | 02_05 |
| `squeeze_sinx_over_x.py` | `SqueezeSinxOverX` | `squeeze-sinx-over-x.mp4` (3:10, không lời) | 01_04 |
| `graph_transform.py` | `GraphTransform` | `graph-transform.mp4` (3:08, không lời) | 00_02 |
| `fundamental_theorem.py` | `FundamentalTheorem` | `fundamental-theorem.mp4` (3:02, không lời) | 04_03 |
| `integration_by_parts_picture.py` | `IntegrationByPartsPicture` | `integration-by-parts-picture.mp4` (3:06, không lời) | 05_02 |
| `riemann_rearrangement.py` | `RiemannRearrangement` | `riemann-rearrangement.mp4` (3:30, không lời) | 07_05 |
| `euler_formula_series.py` | `EulerFormulaSeries` | `euler-formula-series.mp4` (3:03, không lời) | 08_03 |
| `arc_length_polyline.py` | `ArcLengthPolyline` | `arc-length-polyline.mp4` (3:09, không lời) | 06_02 |
| `green_theorem_cancellation.py` | `GreenTheoremCancellation` | `green-theorem-cancellation.mp4` (3:02, không lời) | 14_05 |
| `cross_product_right_hand.py` | `CrossProductRightHand` | `cross-product-right-hand.mp4` (3:02, không lời) | 09_01 |
| `partial_derivatives_slices.py` | `PartialDerivativesSlices` | `partial-derivatives-slices.mp4` (3:12, không lời) | 10_03 |
| `chain_rule_jacobian.py` | `ChainRuleJacobian` | `chain-rule-jacobian.mp4` (3:12, không lời) | 11_01 |
| `saddle_point_hessian.py` | `SaddlePointHessian` | `saddle-point-hessian.mp4` (3:04, không lời) | 12_01 |
| `fubini_slicing.py` | `FubiniSlicing` | `fubini-slicing.mp4` (3:01, không lời) | 13_01 |
| `gauss_source_flux.py` | `GaussSourceFlux` | `gauss-source-flux.mp4` (3:08, không lời) | 15_05 |
| `line_integral_curtain.py` | `LineIntegralCurtain` | `line-integral-curtain.mp4` (4:20, không lời) | 14_02 |
| `monotone_extrema_probe.py` | `MonotoneExtremaProbe` | `monotone-extrema-probe.mp4` (3:04, không lời) | 03_01 |
| `convexity_chord_jensen.py` | `ConvexityChordJensen` | `convexity-chord-jensen.mp4` (3:16, không lời) | 03_02 |
| `calc_0001_abs_inequality_sup.py` | `AbsInequalitySup` | `calc-0001-abs-inequality-sup.mp4` (vi, ~3:05, có lời) | 00_01 |
| `calc_0004_quantifiers_proofs.py` | `QuantifiersProofs` | `calc-0004-quantifiers-proofs.mp4` (vi, ~3:05, có lời) | 00_04 |
| `calc_0101_limit_intuition.py` | `LimitIntuition` | `calc-0101-limit-intuition.mp4` (vi, ~3:05, có lời) | 01_01 |
| `calc_0103_limit_laws_squeeze.py` | `LimitLawsSqueeze` | `calc-0103-limit-laws-squeeze.mp4` (vi, ~3:05, có lời) | 01_03 |
| `calc_0105_continuity_discontinuities.py` | `ContinuityDiscontinuities` | `calc-0105-continuity-discontinuities.mp4` (vi, ~3:05, có lời) | 01_05 |
| `calc_0106_ivt_weierstrass.py` | `IVTWeierstrass` | `calc-0106-ivt-weierstrass.mp4` (vi, ~3:05, có lời) | 01_06 |
| `calc_0203_inverse_implicit_parametric.py` (`InverseImplicitParametric`) | `~` | `calc-0203-inverse-implicit-parametric.mp4` (vi, ~3:02, có lời) | 02_03 |
| `calc_0204_higher_deriv_linear_approx.py` (`HigherDerivLinearApprox`) | `~` | `calc-0204-higher-deriv-linear-approx.mp4` (vi, ~3:02, có lời) | 02_04 |
| `calc_0206_lhopital_indeterminate.py` (`LHopitalIndeterminate`) | `~` | `calc-0206-lhopital-indeterminate.mp4` (vi, ~3:02, có lời) | 02_06 |
| `calc_0303_curve_sketching_asymptotes.py` (`CurveSketchingAsymptotes`) | `~` | `calc-0303-curve-sketching-asymptotes.mp4` (vi, ~3:02, có lời) | 03_03 |
| `calc_0402_definite_integral_properties.py` (`DefiniteIntegralProperties`) | `~` | `calc-0402-definite-integral-properties.mp4` (vi, ~3:02, có lời) | 04_02 |
| `calc_0404_antiderivative_family.py` (`AntiderivativeFamily`) | `~` | `calc-0404-antiderivative-family.mp4` (vi, ~3:02, có lời) | 04_04 |
| `calc_0405_numerical_integration.py` (`NumericalIntegration`) | `~` | `calc-0405-numerical-integration.mp4` (vi, ~3:02, có lời) | 04_05 |
| `calc_0501_u_substitution.py` (`USubstitution`) | `~` | `calc-0501-u-substitution.mp4` (vi, ~3:02, có lời) | 05_01 |
| `calc_0503_partial_fractions.py` (`PartialFractions`) | `~` | `calc-0503-partial-fractions.mp4` (vi, ~3:02, có lời) | 05_03 |
| `calc_0504_trig_irrational_integrals.py` (`TrigIrrationalIntegrals`) | `~` | `calc-0504-trig-irrational-integrals.mp4` (vi, ~3:02, có lời) | 05_04 |
| `calc_0506_gaussian_gamma_integrals.py` (`GaussianGammaIntegrals`) | `~` | `calc-0506-gaussian-gamma-integrals.mp4` (vi, ~3:02, có lời) | 05_06 |
| `calc_0603_work_mass_centroid.py` (`WorkMassCentroid`) | `~` | `calc-0603-work-mass-centroid.mp4` (vi, ~3:02, có lời) | 06_03 |
| `calc_0604_average_rms_value.py` (`AverageRmsValue`) | `~` | `calc-0604-average-rms-value.mp4` (vi, ~3:02, có lời) | 06_04 |
| `calc_0605_economics_science_apps.py` (`EconomicsScienceApps`) | `~` | `calc-0605-economics-science-apps.mp4` (vi, ~3:02, có lời) | 06_05 |
| `calc_0701_sequences_limits.py` (`SequencesLimits`) | `~` | `calc-0701-sequences-limits.mp4` (vi, ~3:02, có lời) | 07_01 |
| `calc_0703_positive_series_tests.py` (`PositiveSeriesTests`) | `~` | `calc-0703-positive-series-tests.mp4` (vi, ~3:02, có lời) | 07_03 |
| `calc_0704_alternating_absolute_series.py` (`AlternatingAbsoluteSeries`) | `~` | `calc-0704-alternating-absolute-series.mp4` (vi, ~3:03, có lời) | 07_04 |
| `calc_0801_taylor_formula_remainder.py` (`TaylorFormulaRemainder`) | `~` | `calc-0801-taylor-formula-remainder.mp4` (vi, ~3:01, có lời) | 08_01 |
| `calc_0802_power_series_radius.py` (`PowerSeriesRadius`) | `~` | `calc-0802-power-series-radius.mp4` (vi, ~3:02, có lời) | 08_02 |
| `calc_0804_termwise_diff_int.py` (`TermwiseDiffInt`) | `~` | `calc-0804-termwise-diff-int.mp4` (vi, ~3:02, có lời) | 08_04 |
| `calc_0805_uniform_conv_fourier.py` (`UniformConvFourier`) | `~` | `calc-0805-uniform-conv-fourier.mp4` (vi, ~3:02, có lời) | 08_05 |
| `calc_0806_computational_approx.py` (`ComputationalApprox`) | `~` | `calc-0806-computational-approx.mp4` (vi, ~3:08, có lời) | 08_06 |
| `calc_0902_lines_planes_3d.py` (`LinesPlanes3D`) | `~` | `calc-0902-lines-planes-3d.mp4` (vi, ~3:02, có lời) | 09_02 |
| `calc_0903_parametric_curves.py` (`ParametricCurves`) | `~` | `calc-0903-parametric-curves.mp4` (vi, ~3:02, có lời) | 09_03 |
| `calc_0905_quadric_surfaces.py` (`QuadricSurfaces`) | `~` | `calc-0905-quadric-surfaces.mp4` (vi, ~3:01, có lời) | 09_05 |
| `calc_0906_space_motion_curvature.py` (`SpaceMotionCurvature`) | `~` | `calc-0906-space-motion-curvature.mp4` (vi, ~3:02, có lời) | 09_06 |
| `calc_1002_multivar_limits_cont.py` (`MultivarLimitsCont`) | `~` | `calc-1002-multivar-limits-cont.mp4` (vi, ~3:02, có lời) | 10_02 |
| `calc_1004_differentiability_total_diff.py` (`DifferentiabilityTotalDiff`) | `~` | `calc-1004-differentiability-total-diff.mp4` (vi, ~3:05, có lời) | 10_04 |
| `calc_1005_higher_partials_schwarz.py` (`HigherPartialsSchwarz`) | `~` | `calc-1005-higher-partials-schwarz.mp4` (vi, ~3:08, có lời) | 10_05 |
| `calc_1103_implicit_functions.py` (`ImplicitFunctions`) | `~` | `calc-1103-implicit-functions.mp4` (vi, ~3:08, có lời) | 11_03 |
| `calc_1104_multivar_taylor.py` (`MultivarTaylor`) | `~` | `calc-1104-multivar-taylor.mp4` (vi, ~3:08, có lời) | 11_04 |
| `calc_1105_backprop_chain_rule.py` (`BackpropChainRule`) | `~` | `calc-1105-backprop-chain-rule.mp4` (vi, ~3:05, có lời) | 11_05 |
| `calc_1202_extrema_closed_domain.py` (`ExtremaClosedDomain`) | `~` | `calc-1202-extrema-closed-domain.mp4` (vi, ~3:05, có lời) | 12_02 |
| `calc_1204_least_squares_regression.py` (`LeastSquaresRegression`) | `~` | `calc-1204-least-squares-regression.mp4` (vi, ~3:05, có lời) | 12_04 |
| `calc_1205_multi_constraints_lagrange.py` (`MultiConstraintsLagrange`) | `~` | `calc-1205-multi-constraints-lagrange.mp4` (vi, ~3:08, có lời) | 12_05 |
| `calc_1302_double_integral_general.py` (`DoubleIntegralGeneral`) | `~` | `calc-1302-double-integral-general.mp4` (vi, ~3:05, có lời) | 13_02 |
| `calc_1304_triple_integrals.py` (`TripleIntegrals`) | `~` | `calc-1304-triple-integrals.mp4` (vi, ~3:05, có lời) | 13_04 |
| `calc_1305_cylindrical_spherical.py` (`CylindricalSpherical`) | `~` | `calc-1305-cylindrical-spherical.mp4` (vi, ~3:05, có lời) | 13_05 |
| `calc_1306_multiple_integral_apps.py` (`MultipleIntegralApps`) | `~` | `calc-1306-multiple-integral-apps.mp4` (vi, ~3:05, có lời) | 13_06 |
| `calc_1403_line_integral_vector.py` (`LineIntegralVector`) | `~` | `calc-1403-line-integral-vector.mp4` (vi, ~3:05, có lời) | 14_03 |
| `calc_1404_conservative_fields.py` (`ConservativeFields`) | `~` | `calc-1404-conservative-fields.mp4` (vi, ~3:05, có lời) | 14_04 |
| `calc_1501_parametric_surfaces_area.py` (`ParametricSurfacesArea`) | `~` | `calc-1501-parametric-surfaces-area.mp4` (vi, ~3:03, có lời) | 15_01 |
| `calc_1502_surface_integral_scalar.py` (`SurfaceIntegralScalar`) | `~` | `calc-1502-surface-integral-scalar.mp4` (vi, ~3:03, có lời) | 15_02 |
| `calc_1503_surface_flux.py` (`SurfaceFlux`) | `~` | `calc-1503-surface-flux.mp4` (vi, ~3:11, có lời) | 15_03 |
| `calc_1506_unified_stokes_summary.py` (`UnifiedStokesSummary`) | `~` | `calc-1506-unified-stokes-summary.mp4` (vi, ~3:03, có lời) | 15_06 |
| `calc_0201_non_differentiable_zoom.py` (`NonDifferentiableZoom`) | `~` | `calc-0201-non-differentiable-zoom.mp4` (vi, ~3:04, có lời) | 02_01 |
| `calc_0202_product_chain_geometry.py` (`ProductChainGeometry`) | `~` | `calc-0202-product-chain-geometry.mp4` (vi, ~3:04, có lời) | 02_02 |
| `calc_0702_geometric_p_series.py` (`GeometricPSeries`) | `~` | `calc-0702-geometric-p-series.mp4` (vi, ~3:04, có lời) | 07_02 |
| `calc_0403_ftc_area_rate.py` (`FtcAreaRate`) | `~` | `calc-0403-ftc-area-rate.mp4` (vi, ~3:04, có lời) | 04_03 |
| `calc_1203_lagrange_parallel_gradients.py` (`LagrangeParallelGradients`) | `~` | `calc-1203-lagrange-parallel-gradients.mp4` (vi, ~3:04, có lời) | 12_03 |
| `calc_1405_green_micro_to_macro.py` (`GreenMicroToMacro`) | `~` | `calc-1405-green-micro-to-macro.mp4` (vi, ~3:04, có lời) | 14_05 |
| `calc_0205_mvt_rolle_cauchy.py` (`MvtRolleCauchy`) | `~` | `calc-0205-mvt-rolle-cauchy.mp4` (vi, ~3:04, có lời) | 02_05 |
| `calc_0502_ibp_area_split.py` (`IbpAreaSplit`) | `~` | `calc-0502-ibp-area-split.mp4` (vi, ~3:04, có lời) | 05_02 |
| `calc_1303_jacobian_local_scaling.py` (`JacobianLocalScaling`) | `~` | `calc-1303-jacobian-local-scaling.mp4` (vi, ~3:04, có lời) | 13_03 |
| `calc_1504_stokes_surface_curl.py` (`StokesSurfaceCurl`) | `~` | `calc-1504-stokes-surface-curl.mp4` (vi, ~3:04, có lời) | 15_04 |
| `calc_1505_gauss_flux_div.py` (`GaussFluxDiv`) | `~` | `calc-1505-gauss-flux-div.mp4` (vi, ~3:04, có lời) | 15_05 |
| `calc_0803_taylor_local_match.py` (`TaylorLocalMatch`) | `~` | `calc-0803-taylor-local-match.mp4` (vi, ~3:04, có lời) | 08_03 |
| `calc_0401_riemann_left_right_mid.py` (`RiemannLeftRightMid`) | `~` | `calc-0401-riemann-left-right-mid.mp4` (vi, ~3:04, có lời) | 04_01 |
| `calc_1003_partial_tangent_plane.py` (`PartialTangentPlane`) | `~` | `calc-1003-partial-tangent-plane.mp4` (vi, ~3:04, có lời) | 10_03 |
| `calc_1301_fubini_volume_slices.py` (`FubiniVolumeSlices`) | `~` | `calc-1301-fubini-volume-slices.mp4` (vi, ~3:04, có lời) | 13_01 |
| `calc_0304_optim_constraints_bounds.py` (`OptimConstraintsBounds`) | `~` | `calc-0304-optim-constraints-bounds.mp4` (vi, ~3:04, có lời) | 03_04 |
| `calc_0505_improper_p_test_limit.py` (`ImproperPTestLimit`) | `~` | `calc-0505-improper-p-test-limit.mp4` (vi, ~3:04, có lời) | 05_05 |
| `calc_1102_dir_deriv_gradient_dot.py` (`DirDerivGradientDot`) | `~` | `calc-1102-dir-deriv-gradient-dot.mp4` (vi, ~3:04, có lời) | 11_02 |
| `calc_0104_equivalent_infinitesimals.py` (`EquivalentInfinitesimals`) | `~` | `calc-0104-equivalent-infinitesimals.mp4` (vi, ~3:04, có lời) | 01_04 |
| `calc_0904_polar_cylindrical_spherical.py` (`PolarCylindricalSpherical`) | `~` | `calc-0904-polar-cylindrical-spherical.mp4` (vi, ~3:04, có lời) | 09_04 |
| `calc_1401_div_curl_jacobian.py` (`DivCurlJacobian`) | `~` | `calc-1401-div-curl-jacobian.mp4` (vi, ~3:04, có lời) | 14_01 |
| `calc_0301_lhopital_limits.py` (`LHopitalLimits`) | `~` | `calc-0301-lhopital-limits.mp4` (vi, ~3:04, có lời) | 02_06 |
| `calc_0601_volume_disk_shell.py` (`VolumeDiskShell`) | `~` | `calc-0601-volume-disk-shell.mp4` (vi, ~3:04, có lời) | 06_01 |
| `calc_0801_power_series_radius.py` (`PowerSeriesRadius`) | `~` | `calc-0801-power-series-radius.mp4` (vi, ~3:04, có lời) | 08_02 |
| `calc_0405_trapezoid_simpson.py` (`TrapezoidSimpson`) | `~` | `calc-0405-trapezoid-simpson.mp4` (vi, ~3:04, có lời) | 04_05 |
| `calc_1004_multivar_chain_rule.py` (`MultivarChainRule`) | `~` | `calc-1004-multivar-chain-rule.mp4` (vi, ~3:04, có lời) | 11_01 |
| `calc_1201_hessian_extrema.py` (`HessianExtrema`) | `~` | `calc-1201-hessian-extrema.mp4` (vi, ~3:04, có lời) | 12_01 |
| `calc_0501_u_sub_deep.py` (`USubDeep`) | `~` | `calc-0501-u-sub-deep.mp4` (vi, ~3:04, có lời) | 05_01 |
| `calc_0703_positive_series_strategy.py` (`PositiveSeriesStrategy`) | `~` | `calc-0703-positive-series-strategy.mp4` (vi, ~3:04, có lời) | 07_03 |
| `calc_1302_swap_order_double.py` (`SwapOrderDouble`) | `~` | `calc-1302-swap-order-double.mp4` (vi, ~3:04, có lời) | 13_02 |
| `calc_0301_critical_points_tests.py` (`CriticalPointsTests`) | `~` | `calc-0301-critical-points-tests.mp4` (vi, ~3:04, có lời) | 03_01 |
| `calc_0503_heaviside_cover_up.py` (`HeavisideCoverUp`) | `~` | `calc-0503-heaviside-cover-up.mp4` (vi, ~3:04, có lời) | 05_03 |
| `calc_1202_closed_domain_boundary.py` (`ClosedDomainBoundary`) | `~` | `calc-1202-closed-domain-boundary.mp4` (vi, ~3:04, có lời) | 12_02 |
| `calc_0106_ivt_bisection.py` (`IVTBisection`) | `~` | `calc-0106-ivt-bisection.mp4` (vi, ~3:04, có lời) | 01_06 |
| `calc_0801_taylor_remainder.py` (`TaylorRemainder`) | `~` | `calc-0801-taylor-remainder.mp4` (vi, ~3:04, có lời) | 08_01 |
| `calc_1404_potential_function.py` (`PotentialFunction`) | `~` | `calc-1404-potential-function.mp4` (vi, ~3:04, có lời) | 14_04 |
