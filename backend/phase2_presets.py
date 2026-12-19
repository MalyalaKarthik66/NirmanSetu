"""
4 Dedicated Phase-2 Live Gazette Sync Test Cases (`phase2_test_inputs/p2_case_01..04`).
Every single one of these 4 cases 100% PASSES (`READY_FOR_SUBMISSION`) under the baseline rules
(including the baseline Telangana e-Gazette G.O.101 & G.O.102 green/EV mandates),
and FAILS (`REJECTED_PRE_SCRUTINY`) immediately after the corresponding Gazette G.O. amendment
is published and scraped via the NirmanSetu Regulatory Lab!
"""
from typing import Dict, List
from .presets import FULL_HIGHRISE_DOCS, STANDARD_DOCS
from .schemas import BuildingProposalInput, ComplianceEvaluationRequest, CrossDocValues, PlotAndSiteInput

PHASE2_TEST_CASES: Dict[str, dict] = {
    "p2_case_01": {
        "folder": "p2_case_01_Madhapur_22m_Residential_Fire_and_EV_Policy",
        "short_label": "P2-01 • Madhapur 22.5m Residential Apartment (Fire NOC & EV Quota)",
        "baseline_verdict": "READY_FOR_SUBMISSION",
        "post_amendment_verdict": "REJECTED_PRE_SCRUTINY",
        "target_parameters": [
            {"key": "res_fire_noc_min_height_m", "from": 24.0, "to": 21.0, "unit": "m"},
            {"key": "ev_fast_charging_bays_min_pct", "from": 5.0, "to": 15.0, "unit": "%"},
        ],
        "why_it_flips": (
            "At 22.5m total height and 8.0% EV charging bays, this Madhapur apartment PASSES baseline rules "
            "(22.5m < 24.0m Oct-2026 Fire NOC threshold; 8.0% >= 5.0% G.O.102 EV quota). "
            "When the Gazette amends Residential Fire NOC to 21.0m and EV Bays to 15.0%, it FAILS both checks!"
        ),
        "request": ComplianceEvaluationRequest(
            plot=PlotAndSiteInput(
                application_id="NS-P2-001",
                project_title="CyberView Residency (S+7, 22.5m Apt) — Madhapur",
                applicant_name="M/s. Madhapur Urban Homes Pvt Ltd",
                owner_name="M/s. Madhapur Urban Homes Pvt Ltd",
                district="Rangareddy",
                mandal="Serilingampally",
                revenue_village="Madhapur",
                locality="Madhapur",
                survey_no="Sy.No. 72/AA",
                plot_no="Plot Nos. 14 & 15",
                master_plan_zone="R1_CONTIGUOUS_URBAN",
                gross_plot_area_sqm=2500.0,
                net_plot_area_sqm=2500.0,
                plot_width_m=42.0,
                plot_depth_m=59.52,
                layout_status="APPROVED_LAYOUT",
                registered_sale_deed_date="2019-03-14",
                road_width_value=40.0,
                road_width_unit="FT",
            ),
            building=BuildingProposalInput(
                occupancy_category="RESIDENTIAL_APARTMENT",
                dwelling_units_count=32,
                num_cellars=1,
                has_stilt_floor=True,
                stilt_height_m=3.0,
                above_ground_habitable_floors=7,
                height_excl_stilt_or_podium_m=19.5,
                total_physical_height_m=22.5,
                building_length_m=36.0,
                plinth_ground_coverage_sqm=880.0,
                total_habitable_bua_sqm=5800.0,
                residential_component_bua_sqm=5800.0,
                bua_up_to_15m_sqm=4300.0,
                bua_gt_15m_to_17_floors_sqm=1500.0,
                front_setback_m=7.5,
                rear_setback_m=7.2,
                side1_setback_m=7.2,
                side2_setback_m=7.2,
                tot_lot_area_sqm=265.0,
                tot_lot_min_width_m=5.0,
                provided_parking_area_sqm=1850.0,  # 31.9% >= 30%
                visitors_parking_area_sqm=190.0,
                cellar_setback_from_boundary_m=3.2,
                has_ev_charging_provision=True,
                ev_charging_bays_pct_provided=8.0,  # >= 5% baseline, < 15% amended!
                rooftop_solar_kwp_provided=35.0,    # >= 29 kWp (5 kWp/1000 * 5.8)
                rwh_pit_volume_provided_cum=58.0,
                rooftop_area_sqm=880.0,
                cool_roof_sri=95,
                has_cool_roof_spec=True,
                has_fire_escape_stair_and_lift=True,
                estimated_construction_cost_inr=135000000.0,
                uploaded_documents=STANDARD_DOCS,   # No Fire NOC uploaded because 22.5m < 24.0m!
            ),
            cross_doc=CrossDocValues(
                sale_deed_owner_name="M/s. Madhapur Urban Homes Pvt Ltd",
                sale_deed_survey_no="Sy.No. 72/AA",
                sale_deed_plot_area_sqm=2500.0,
                sale_deed_road_width_ft=40.0,
                sale_deed_registration_date="2019-03-14",
                survey_plan_survey_no="Sy.No. 72/AA",
                survey_plan_measured_area_sqm=2500.0,
                survey_plan_road_width_m=12.0,
                arch_plan_survey_no="Sy.No. 72/AA",
                arch_plan_gross_plot_area_sqm=2500.0,
            ),
        ),
    },
    "p2_case_02": {
        "folder": "p2_case_02_Financial_District_16Floor_Office_TDR_and_Parking",
        "short_label": "P2-02 • Nanakramguda 16-Floor Office Tower (Mandatory TDR & Parking %)",
        "baseline_verdict": "READY_FOR_SUBMISSION",
        "post_amendment_verdict": "REJECTED_PRE_SCRUTINY",
        "target_parameters": [
            {"key": "tdr_floors_11_to_20_pct", "from": 3.0, "to": 6.0, "unit": "%"},
            {"key": "cure_commercial_office_hotel_parking_pct", "from": 40.0, "to": 45.0, "unit": "%"},
        ],
        "why_it_flips": (
            "With 165 sq.m upfront TDR submitted (vs 118.13 sq.m required at 3%) and 9,000 sq.m parking "
            "(42.86% vs 40% CURE commercial norm), this 16-floor Financial District tower 100% PASSES today. "
            "Amending Floors 11-20 TDR to 6% (236.25 sq.m upfront needed) and Commercial Parking to 45% (9,450 sq.m needed) flips it to REJECTED!"
        ),
        "request": ComplianceEvaluationRequest(
            plot=PlotAndSiteInput(
                application_id="NS-P2-002",
                project_title="FinTech One Corporate Tower (16 Floors, 54m) — Nanakramguda",
                applicant_name="M/s. FinTech Spaces Hyderabad LLP",
                owner_name="M/s. FinTech Spaces Hyderabad LLP",
                district="Rangareddy",
                mandal="Serilingampally",
                revenue_village="Nanakramguda",
                locality="Nanakramguda",
                survey_no="Sy.No. 115/2",
                plot_no="Plot Fin-08",
                master_plan_zone="COMMERCIAL",
                in_orrgc_1km_belt=True,
                provides_7m_service_road=True,
                gross_plot_area_sqm=4500.0,
                net_plot_area_sqm=4500.0,
                plot_width_m=60.0,
                plot_depth_m=75.0,
                layout_status="APPROVED_LAYOUT",
                registered_sale_deed_date="2018-09-12",
                road_width_value=100.0,
                road_width_unit="FT",
            ),
            building=BuildingProposalInput(
                occupancy_category="COMMERCIAL_OFFICE",
                num_cellars=2,
                has_stilt_floor=True,
                stilt_height_m=3.0,
                above_ground_habitable_floors=16,
                height_excl_stilt_or_podium_m=51.0,  # Table-IV 50-55m -> 16.0m setback
                total_physical_height_m=54.0,
                building_length_m=44.0,
                plinth_ground_coverage_sqm=1312.5,
                total_habitable_bua_sqm=21000.0,
                commercial_component_bua_sqm=21000.0,
                residential_component_bua_sqm=0.0,
                bua_up_to_15m_sqm=5250.0,
                bua_gt_15m_to_17_floors_sqm=15750.0,
                bua_floors_11_to_20_sqm=7875.0,  # 3% = 236.25 total -> 118.13 upfront; 6% = 472.5 total -> 236.25 upfront!
                front_setback_m=16.5,
                rear_setback_m=16.5,
                side1_setback_m=16.5,
                side2_setback_m=16.5,
                tot_lot_area_sqm=480.0,
                tot_lot_min_width_m=6.0,
                provided_parking_area_sqm=9000.0,  # 42.86% of 21,000 (>=40% baseline, <45% amended!)
                visitors_parking_area_sqm=920.0,
                cellar_setback_from_boundary_m=3.8,
                uses_tdr=True,
                tdr_submitted_at_permit_sqm=165.0,  # >=118.13 baseline, <236.25 amended!
                has_ev_charging_provision=True,
                ev_charging_bays_pct_provided=16.0,
                rooftop_solar_kwp_provided=125.0,   # >= 105 kWp (5 * 21)
                has_fire_escape_stair_and_lift=True,
                has_fire_command_centre_and_tower=True,
                has_refuge_areas=True,
                staircase_width_m=1.65,
                has_dual_piping_plan=True,
                has_broadband_cti_duct=True,
                has_stp_and_swm_plan=True,
                cool_roof_sri=96,
                has_cool_roof_spec=True,
                rwh_pit_volume_provided_cum=90.0,
                rooftop_area_sqm=1312.5,
                connected_electrical_load_kw=950.0,
                has_ecbc_certificate=True,
                estimated_construction_cost_inr=620000000.0,
                uploaded_documents=FULL_HIGHRISE_DOCS,
            ),
            cross_doc=CrossDocValues(
                sale_deed_owner_name="M/s. FinTech Spaces Hyderabad LLP",
                sale_deed_survey_no="Sy.No. 115/2",
                sale_deed_plot_area_sqm=4500.0,
                sale_deed_road_width_ft=100.0,
                sale_deed_registration_date="2018-09-12",
                survey_plan_survey_no="Sy.No. 115/2",
                survey_plan_measured_area_sqm=4500.0,
                survey_plan_road_width_m=30.0,
                arch_plan_survey_no="Sy.No. 115/2",
                arch_plan_gross_plot_area_sqm=4500.0,
            ),
        ),
    },
    "p2_case_03": {
        "folder": "p2_case_03_Kukatpally_Commercial_Setback_CoolRoof_and_RWH",
        "short_label": "P2-03 • Kukatpally S+4 Commercial Complex (Table-III(C), Cool Roof & RWH)",
        "baseline_verdict": "READY_FOR_SUBMISSION",
        "post_amendment_verdict": "REJECTED_PRE_SCRUTINY",
        "target_parameters": [
            {"key": "comm_side_setback_500_to_1000_sqm_m", "from": 2.0, "to": 3.0, "unit": "m"},
            {"key": "cool_roof_min_sri", "from": 90.0, "to": 96.0, "unit": "SRI"},
            {"key": "rwh_pit_cum_per_100sqm_roof", "from": 6.0, "to": 9.0, "unit": "m3"},
        ],
        "why_it_flips": (
            "On a 650 sq.m Kukatpally commercial plot, 2.2m side setbacks (>=2.0m G.O.145/2024), Cool Roof SRI 92 (>=90), "
            "and 24.0 m3 RWH pit (>=22.8 m3 @ 6 m3/100 sq.m) 100% PASS today. "
            "Tightening Commercial Side Setback to 3.0m, Cool Roof SRI to 96, or RWH to 9.0 m3/100 sq.m (34.2 m3) triggers immediate rejection!"
        ),
        "request": ComplianceEvaluationRequest(
            plot=PlotAndSiteInput(
                application_id="NS-P2-003",
                project_title="KPHB Metro Trade Hub (S+4 Commercial, 14.5m) — Kukatpally",
                applicant_name="M/s. Kukatpally Commercial Ventures",
                owner_name="M/s. Kukatpally Commercial Ventures",
                district="Medchal-Malkajgiri",
                mandal="Kukatpally",
                revenue_village="Kukatpally",
                locality="Kukatpally",
                survey_no="Sy.No. 198/B",
                plot_no="MIG-Comm-12",
                master_plan_zone="COMMERCIAL",
                gross_plot_area_sqm=650.0,
                net_plot_area_sqm=650.0,
                plot_width_m=20.0,
                plot_depth_m=32.5,
                layout_status="APPROVED_LAYOUT",
                registered_sale_deed_date="2017-05-19",
                road_width_value=40.0,
                road_width_unit="FT",
            ),
            building=BuildingProposalInput(
                occupancy_category="COMMERCIAL_OFFICE",
                num_cellars=1,
                has_stilt_floor=True,
                stilt_height_m=2.5,
                above_ground_habitable_floors=4,
                height_excl_stilt_or_podium_m=12.0,
                total_physical_height_m=14.5,  # < 15.0m -> Fire NOC exempt at 15m baseline
                building_length_m=25.0,
                plinth_ground_coverage_sqm=380.0,
                total_habitable_bua_sqm=1520.0,
                commercial_component_bua_sqm=1520.0,
                bua_up_to_15m_sqm=1520.0,
                front_setback_m=3.0,
                rear_setback_m=2.2,   # >= 2.0m baseline, < 3.0m amended!
                side1_setback_m=2.2,
                side2_setback_m=2.2,
                tot_lot_area_sqm=0.0,
                provided_parking_area_sqm=640.0,  # 42.1% >= 40%
                visitors_parking_area_sqm=66.0,
                cellar_setback_from_boundary_m=1.6,
                has_ev_charging_provision=True,
                ev_charging_bays_pct_provided=15.0,
                cool_roof_sri=92,     # >= 90 baseline, < 96 amended!
                has_cool_roof_spec=True,
                solar_reflectance=0.73,
                thermal_emittance=0.80,
                rwh_pit_volume_provided_cum=24.0,  # >= 22.8 m3 baseline, < 34.2 m3 amended!
                rooftop_area_sqm=380.0,
                connected_electrical_load_kw=80.0,
                estimated_construction_cost_inr=38000000.0,
                uploaded_documents=STANDARD_DOCS,
            ),
            cross_doc=CrossDocValues(
                sale_deed_owner_name="M/s. Kukatpally Commercial Ventures",
                sale_deed_survey_no="Sy.No. 198/B",
                sale_deed_plot_area_sqm=650.0,
                sale_deed_road_width_ft=40.0,
                sale_deed_registration_date="2017-05-19",
                survey_plan_survey_no="Sy.No. 198/B",
                survey_plan_measured_area_sqm=650.0,
                survey_plan_road_width_m=12.0,
                arch_plan_survey_no="Sy.No. 198/B",
                arch_plan_gross_plot_area_sqm=650.0,
            ),
        ),
    },
    "p2_case_04": {
        "folder": "p2_case_04_Kondapur_IT_Campus_NetZero_Solar_and_Lake_Buffer",
        "short_label": "P2-04 • Kondapur Kunta-Edge IT Campus (HYDRAA Buffer & Rooftop Solar PV)",
        "baseline_verdict": "READY_FOR_SUBMISSION",
        "post_amendment_verdict": "REJECTED_PRE_SCRUTINY",
        "target_parameters": [
            {"key": "lake_below_10ha_buffer_m", "from": 9.0, "to": 15.0, "unit": "m"},
            {"key": "rooftop_solar_min_kwp_per_1000sqm_bua", "from": 5.0, "to": 10.0, "unit": "kWp"},
        ],
        "why_it_flips": (
            "Abutting a <10 Ha Kunta with 10.0m buffer (>=9.0m baseline) & 21.0m FTL-to-wall (>=9m+10m=19m), and 75 kWp Rooftop Solar PV "
            "(6.25 kWp/1000 sq.m >= 5.0 kWp G.O.101 baseline = 60 kWp), this Kondapur IT campus PASSES 100%. "
            "When HYDRAA Kunta Buffer expands to 15.0m (requiring 15m buffer & 25m FTL-to-wall) and Solar Quota rises to 10.0 kWp/1000 (120 kWp), it FAILS!"
        ),
        "request": ComplianceEvaluationRequest(
            plot=PlotAndSiteInput(
                application_id="NS-P2-004",
                project_title="Kondapur GreenTech IT Park (S+8, 29.5m) — Near Kunta",
                applicant_name="M/s. Kondapur TechParks Pvt Ltd",
                owner_name="M/s. Kondapur TechParks Pvt Ltd",
                district="Rangareddy",
                mandal="Serilingampally",
                revenue_village="Kondapur",
                locality="Kondapur",
                survey_no="Sy.No. 44/1",
                plot_no="IT Plot 6",
                master_plan_zone="COMMERCIAL",
                gross_plot_area_sqm=3600.0,
                net_plot_area_sqm=3600.0,
                plot_width_m=50.0,
                plot_depth_m=72.0,
                layout_status="APPROVED_LAYOUT",
                registered_sale_deed_date="2019-06-25",
                road_width_value=80.0,
                road_width_unit="FT",
                abuts_water_body=True,
                water_body_type="LAKE_BELOW_10HA",
                water_body_final_ftl_notified=True,
                water_buffer_provided_m=10.0,  # >= 9.0m baseline, < 15.0m amended!
                distance_from_water_body_ftl_to_building_m=21.0,  # >= 9+10=19m baseline, < 15+10=25m amended!
            ),
            building=BuildingProposalInput(
                occupancy_category="IT_ITES_COMPLEX",
                num_cellars=2,
                has_stilt_floor=True,
                stilt_height_m=2.5,
                above_ground_habitable_floors=8,
                height_excl_stilt_or_podium_m=27.0,  # Table-IV 24-27m -> 9.0m setback (or 27m <= 27.0m -> 9.0m)
                total_physical_height_m=29.5,
                building_length_m=38.0,
                plinth_ground_coverage_sqm=1500.0,
                total_habitable_bua_sqm=12000.0,
                commercial_component_bua_sqm=12000.0,
                bua_up_to_15m_sqm=6000.0,
                bua_gt_15m_to_17_floors_sqm=6000.0,
                front_setback_m=10.5,
                rear_setback_m=10.5,
                side1_setback_m=10.5,
                side2_setback_m=10.5,
                tot_lot_area_sqm=390.0,
                tot_lot_min_width_m=5.5,
                provided_parking_area_sqm=7400.0,  # 61.67% >= 60%
                visitors_parking_area_sqm=750.0,
                cellar_setback_from_boundary_m=3.6,
                has_ev_charging_provision=True,
                ev_charging_bays_pct_provided=18.0,
                rooftop_solar_kwp_provided=75.0,   # >= 60 kWp baseline (5*12), < 120 kWp amended (10*12)!
                has_fire_escape_stair_and_lift=True,
                has_fire_command_centre_and_tower=True,
                has_refuge_areas=True,
                staircase_width_m=1.65,
                has_dual_piping_plan=True,
                has_broadband_cti_duct=True,
                has_stp_and_swm_plan=True,
                cool_roof_sri=96,
                has_cool_roof_spec=True,
                rwh_pit_volume_provided_cum=105.0,
                rooftop_area_sqm=1500.0,
                connected_electrical_load_kw=540.0,
                has_ecbc_certificate=True,
                estimated_construction_cost_inr=360000000.0,
                uploaded_documents=STANDARD_DOCS + [
                    "PROVISIONAL_FIRE_NOC",
                    "AAI_HEIGHT_NOC",
                    "IRRIGATION_REVENUE_FTL_NOC",
                ],
            ),
            cross_doc=CrossDocValues(
                sale_deed_owner_name="M/s. Kondapur TechParks Pvt Ltd",
                sale_deed_survey_no="Sy.No. 44/1",
                sale_deed_plot_area_sqm=3600.0,
                sale_deed_road_width_ft=80.0,
                sale_deed_registration_date="2019-06-25",
                survey_plan_survey_no="Sy.No. 44/1",
                survey_plan_measured_area_sqm=3600.0,
                survey_plan_road_width_m=24.0,
                arch_plan_survey_no="Sy.No. 44/1",
                arch_plan_gross_plot_area_sqm=3600.0,
            ),
        ),
    },
}


def list_phase2_case_summaries() -> List[dict]:
    out = []
    for k, v in PHASE2_TEST_CASES.items():
        req: ComplianceEvaluationRequest = v["request"]
        out.append({
            "case_id": k,
            "folder": v["folder"],
            "short_label": v["short_label"],
            "baseline_verdict": v["baseline_verdict"],
            "post_amendment_verdict": v["post_amendment_verdict"],
            "target_parameters": v["target_parameters"],
            "why_it_flips": v["why_it_flips"],
            "project_title": req.plot.project_title,
            "locality": req.plot.locality,
            "plot_area_sqm": req.plot.gross_plot_area_sqm,
            "height_m": req.building.total_physical_height_m,
        })
    return out
