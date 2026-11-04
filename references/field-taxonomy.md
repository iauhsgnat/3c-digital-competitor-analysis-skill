# 3C Competitor Field Taxonomy

Use this reference to normalize product-matrix spreadsheets, ecommerce listing data, and product-page extracts.

## Core Field Groups

### Product Identity

Standard fields:
- category
- product_name
- brand
- model_name
- marketplace_id
- sku_count
- variant_count
- product_generation
- launch_or_refresh_year
- source_url
- marketplace
- country_or_region

Common source labels:
- `name`, `产品` -> product_name
- `ASIN` -> marketplace_id
- `Brand` -> brand
- `Model name` -> model_name
- `SKU数量` -> sku_count

### Evidence And Source Provenance

Standard fields:
- source_type
- source_name
- source_url
- source_grade
- country_or_region
- marketplace
- collection_date
- collection_period
- sample_scope
- sample_size
- estimate_method
- confidence_level
- data_owner_or_publisher
- source_skill
- source_provider
- source_url_or_endpoint
- api_endpoint
- tool_version
- query_parameters_redacted
- query_run_id
- provider_metric_name
- provider_metric_definition
- metric_definition_status
- raw_response_path
- paid_call_cost
- credential_requirement
- cache_status
- overlap_group_id

Common source labels:
- `数据来源`, `来源` -> source_name
- `统计周期`, `采集周期` -> collection_period
- `采集日期`, `报告日期` -> collection_date
- `公开数据`, `平台公开数据` -> source_type
- `样本范围`, `统计范围` -> sample_scope
- `样本量`, `评论样本` -> sample_size
- `估算`, `估算方法` -> estimate_method
- `来源 Skill`, `调用 Skill` -> source_skill
- `数据提供商`, `Provider` -> source_provider
- `接口字段`, `原始指标名` -> provider_metric_name
- `响应文件`, `原始响应路径` -> raw_response_path
- `积分消耗`, `调用成本` -> paid_call_cost

Use source provenance to separate market research, platform listings, seller/export data, reviews, and analyst inference. Do not let a single estimated datapoint carry a high-stakes recommendation without marking confidence.

Use `overlap_group_id` to mark rows that may describe the same product, channel, and period across providers. Compare these rows as sensitivity evidence; do not sum them. Store only redacted query parameters and credential requirements, never keys, cookies, tokens, or authorization headers.

### Ecommerce Traction

Standard fields:
- list_price
- street_price
- local_currency_price
- usd_price
- discount_rate
- listing_monthly_sales
- asin_monthly_sales
- monthly_sales_estimate
- category_rank
- review_count
- rating
- promotion_mechanism
- seller_type
- official_store_flag
- sales_metric_type
- sales_units_observed
- sales_revenue_observed
- sales_estimate_low
- sales_estimate_base
- sales_estimate_high
- sales_estimate_provider
- sales_estimate_model_or_version
- sales_period
- channel_coverage
- variant_coverage
- category_bsr_current
- category_bsr_history
- price_history
- promotion_frequency
- stock_status_history
- buy_box_status_history
- review_count_history
- review_velocity
- demand_index
- demand_index_method

Common source labels:
- `EU RRP` -> list_price
- `EU 到手价`, `到手价`, `成交价` -> street_price
- `印尼零售价`, `印尼零售价 (IDR/USD)` -> local_currency_price / usd_price
- `EU listing月销（以DE为例）` -> listing_monthly_sales
- `EU ASIN月销（以DE为例）` -> asin_monthly_sales
- `EU 小类排名` -> category_rank
- `月销量`, `月销量（估算）` -> monthly_sales_estimate
- `评分` -> rating

### Market And Platform Context

Standard fields:
- market_size
- category_size
- category_growth_rate
- ecommerce_gmv
- online_sales_share
- offline_sales_share
- platform
- platform_gmv_share
- platform_visit_share
- platform_monthly_visits
- platform_role
- marketplace_channel_priority
- budget_share
- launch_phase
- launch_timeline
- compliance_requirement
- local_service_requirement
- market_concentration_cr3
- market_concentration_cr5
- white_label_share
- brand_loyalty_signal
- entry_barrier
- market_entry_thesis

Common source labels:
- `市场规模`, `品类规模` -> category_size
- `CAGR`, `增速` -> category_growth_rate
- `GMV份额`, `平台GMV份额` -> platform_gmv_share
- `用户访问率`, `访问份额` -> platform_visit_share
- `月访问量` -> platform_monthly_visits
- `核心优势`, `平台策略` -> platform_role
- `优先级` -> marketplace_channel_priority
- `预算分配`, `预算占比` -> budget_share
- `阶段`, `上市阶段` -> launch_phase
- `时间`, `上市时间线` -> launch_timeline
- `TKDN认证`, `SNI认证`, `Postel认证`, `产品标签`, `保修政策` -> compliance_requirement
- `CR3`, `CR5`, `集中度` -> market_concentration_cr5
- `白牌占比`, `无品牌占比` -> white_label_share
- `品牌忠诚度`, `品牌认知` -> brand_loyalty_signal

### Review And Demand Mining

Standard fields:
- negative_review_rate
- negative_review_reasons
- positive_keywords
- negative_keywords
- scenario_share
- user_scenario
- core_need
- product_requirement
- local_language_keyword
- local_language_phrase
- pain_point_opportunity
- review_sample_scope
- displayed_rating_total
- displayed_text_review_total
- review_denominator_comparable_flag
- review_retrieval_coverage
- review_raw_count
- review_meaningful_text_count
- review_deduplicated_count
- review_duplicate_count
- review_duplicate_rate
- review_coded_count
- review_sampling_method
- review_sample_balance_method
- review_period
- review_attempted_pages
- review_successful_pages
- review_observed_page_or_cursor_count
- review_provider_exposed_cap
- review_collection_stop_reason
- review_completeness_label
- review_sampling_bias
- feedback_type
- target_market
- review_origin_country
- country_basis
- channel_family
- original_source
- original_review_id
- syndication_group_id
- parent_id_kind
- quote_handling
- product_key
- product_match_status
- content_id
- parent_comment_id
- experience_status
- author_role
- disclosure_status
- collection_access_state
- collection_resume_instruction
- collection_user_action_needed
- terminal_evidence_path
- complaint_frequency
- praise_frequency
- return_or_failure_risk
- review_id
- review_permalink
- review_title
- review_rating
- review_date_raw
- review_date_iso
- review_text_original
- review_language
- review_translation
- review_country_or_region
- global_review_flag
- parent_listing_id
- review_seller_or_store
- verified_purchase_flag
- vine_or_incentivized_flag
- review_variant
- helpful_votes
- review_media_count
- review_source_skill
- review_source_provider
- review_source_url_or_endpoint
- review_source_grade
- review_page_or_cursor
- review_sort_mode
- review_rating_filter
- review_verified_filter
- review_query_run_id
- review_collection_date
- review_raw_response_path
- review_paid_call_cost
- review_duplicate_source_count
- review_source_overlap
- review_aspect
- review_sentiment
- aspect_mention_count
- aspect_share_of_sample
- unique_review_mention_count
- unique_review_mention_share
- sentiment_share_by_aspect
- word_cloud_stopword_version
- word_cloud_token_rule
- word_cloud_synonym_dictionary_version
- word_cloud_weight_method
- word_cloud_polarity
- word_cloud_display_weight
- word_cloud_confidence

Common source labels:
- `差评率` -> negative_review_rate
- `主要差评原因` -> negative_review_reasons
- `好评高频关键词` -> positive_keywords
- `差评高频关键词` -> negative_keywords
- `使用场景` -> user_scenario
- `占比（估算）`, `销量占比` -> scenario_share
- `核心需求` -> core_need
- `关键产品要求` -> product_requirement
- `典型印尼语描述`, `印尼语话术`, `本地语言话术` -> local_language_phrase
- `评论统计周期`, `差评来源` -> review_period
- `提及频率`, `按频率排序` -> complaint_frequency

Do not treat `review_velocity`, rank, or `demand_index` as sales. Review percentages require a visible sample denominator. Calculate `review_retrieval_coverage` only when the retrieved review records and displayed text-review denominator have the same listing/variant, marketplace, country, period, and unit. Calculate `negative_review_rate` only from the natural or validly reweighted rating distribution; a critical-review or low-star oversample supports issue discovery, not a population rate.

`country_or_region` is the storefront/channel scope; `review_origin_country` is the explicitly evidenced review origin, and `target_market` is the research brief. A generic provider `country` field must be mapped only after its definition is verified. Language is not a country label. Use `channel_family = forum` for forum feedback and do not reinterpret votes/likes/engagement `score` as star ratings. Keep `original_source`, `original_review_id` and `syndication_group_id` when a retailer syndicates another site's reviews; per-site records can remain visible, but a combined independent-review total must remove confirmed overlap.

### Lifecycle And Event History

Standard fields:
- first_local_sale_date
- launch_date_source
- lifecycle_stage
- lifecycle_confidence
- lifecycle_observation_start
- lifecycle_observation_end
- price_trend
- sales_or_demand_trend
- review_velocity_trend
- promotion_event
- color_refresh_event
- recall_event
- successor_model
- successor_launch_date
- stock_withdrawal_signal

Use `lifecycle_stage = insufficient_history` when the time series cannot support a stage.

### Positioning, Communication And Audience

Standard fields:
- official_slogan_verbatim
- hero_copy_verbatim
- analyst_positioning_summary
- official_claim_order
- claim_category
- claim_proof_type
- claim_caveat
- official_post_id
- official_post_url
- official_post_timestamp
- communication_phase
- communication_channel
- communication_format
- organic_paid_earned
- call_to_action
- offer_or_promotion
- audience_population_type
- audience_country
- audience_period
- audience_sample_or_model
- audience_male_share
- audience_female_share
- audience_unknown_gender_share
- audience_age_distribution
- creator_id
- creator_type
- creator_audience_size
- creator_audience_demographics
- sponsorship_disclosure
- content_direction_codes
- post_views_snapshot
- post_engagement_snapshot

Allowed `audience_population_type` values include `actual_buyers`, `category_buyers`, `site_visitors`, `brand_followers`, and `creator_audience`. Never compare them as if they were the same population.

### Positioning And Claims

Standard fields:
- primary_use_case
- key_claims
- hero_features
- differentiators
- bundled_accessories
- visual_positioning
- target_user
- price_anchor
- selling_point_pillar
- localized_claim
- claim_channel
- price_feasibility
- price_floor
- direct_price_anchor
- premium_price_anchor
- cheaper_value_anchor
- compliance_claims
- warranty_or_service
- spare_part_availability

Common source labels:
- `Special feature` -> hero_features
- `Includes` -> bundled_accessories
- `EU Spare Part Availability Duration` -> spare_part_availability
- `核心卖点`, `差异化支柱` -> selling_point_pillar
- `中文话术`, `印尼语话术` -> localized_claim
- `vs JBL Go 3`, `vs JBL Go 4`, `价格带位置` -> price_anchor
- `适用渠道` -> claim_channel
- `定价可行性`, `目标定价` -> price_feasibility

### Physical And Industrial Design

Standard fields:
- dimensions_original
- dimensions_mm
- weight_original
- weight_g
- color
- material
- finish
- portability_notes
- durability_rating

Common source labels:
- `size`, `Dimensions` -> dimensions_original
- `weight`, `Weight` -> weight_original
- `color` -> color
- `Material` -> material
- `Water Resistance Level` -> durability_rating

## Category Field Packs

### Power Banks / Charging Accessories

Mandatory fields:
- capacity_mah
- estimated_wh
- max_output_w
- charging_protocols
- wireless_charging
- qi2_or_magsafe
- ports
- built_in_cable
- display_screen
- passthrough_charging
- safety_claims
- dimensions_mm
- weight_g

Common source labels:
- `Max` -> max_output_w or charging_protocols
- `battery capability` -> capacity_mah
- `Number of Outlets` -> ports
- `screen` -> display_screen
- `Special feature` includes `Built In Cable` -> built_in_cable
- `Special feature` includes `Wireless Charging`, `Qi2` -> wireless_charging / qi2_or_magsafe

Analysis heuristics:
- Segment by capacity: 5,000mAh pocket, 10,000mAh daily, 20,000mAh travel, 25,000mAh+ laptop/high-power.
- Segment by power: 15W wireless, 20-30W phone fast charge, 45W tablet/ultrabook, 65W+ laptop.
- Watch for spec/value tension: higher capacity and power should be weighed against size, weight, price, and safety credibility.
- Built-in cable, display, Qi2, ultra-thin magnetic design, and multi-port layouts often act as listing-level differentiators.

### Bluetooth Speakers / Portable Audio

Mandatory fields:
- output_power_w
- output_power_type
- battery_life_h
- battery_capacity_mah
- battery_capacity_wh
- dsp_chip
- frequency_response
- bluetooth_version
- connectivity
- channels
- water_resistance
- dimensions_mm
- weight_g
- material
- included_accessories
- range_m
- anti_counterfeit_or_authenticity
- local_warranty
- mic_or_karaoke_support
- strap_or_hook
- distortion_or_noise_claim
- bass_claim

Common source labels:
- `Speaker maximum output power` -> output_power_w
- `输出功率` -> output_power_w
- `Battery Average Life` -> battery_life_h
- `电池/续航`, `续航` -> battery_life_h
- `Battery` -> battery_capacity_mah
- `电池容量` -> battery_capacity_mah
- `Frequency response` -> frequency_response
- `Connectivity technology` -> connectivity
- `Number of Audio Channels` -> channels
- `Bluetooth` -> bluetooth_version
- `蓝牙版本`, `蓝牙版 本` -> bluetooth_version
- `Maximum Range`, `Bluetooth Range` -> range_m
- `Water Resistance Level`, `防水`, `防水等级` -> water_resistance
- `DSP`, `DSP芯片` -> dsp_chip
- `麦克风接口`, `卡拉OK` -> mic_or_karaoke_support
- `挂绳`, `挂绳/扣`, `夹扣` -> strap_or_hook
- `正品保障`, `防伪码`, `官方旗舰店` -> anti_counterfeit_or_authenticity
- `本地保修`, `12个月换新保修` -> local_warranty

Analysis heuristics:
- Segment by use case: pocket speaker, outdoor/travel, bass/loudness, home/desk, rugged/waterproof.
- Battery life, IP rating, weight, included cable, and brand trust often matter as much as raw wattage.
- Be careful with frequency-response claims: ranges may be incomplete or marketing-oriented.
- EU spare-parts duration and charging-cable inclusion can affect compliance and customer perception.
- For Southeast Asia marketplace reports, add a platform lens: Shopee for official-store trust and promotion, TikTok Shop for content/live selling, Tokopedia for brand-sensitive shoppers, and offline retail when the report says offline remains dominant.
- In Indonesia-style audio reports, map user-language keywords to product implications: `baterai awet` -> long battery life, `baterai boros` -> battery pain point, `suara pecah` -> distortion risk, `bass kencang` -> bass/loudness expectation, `barang palsu` -> authenticity trust gap.
- Do not over-score wattage alone. Compare output power with DSP, distortion complaints, battery life, use case, and size/weight.
- For compact speakers, separate "personal quality user" use cases from "party loudness" use cases; the same product can win one and lose the other.

#### Indonesia Portable Speaker Price Bands

Use these as a starting point only when the market/source is Indonesia or a similar Southeast Asia low-to-mid-price marketplace:

- `$1.5-8` / `Rp 25K-130K`: ultra-low-price white-label zone; high volume but severe quality and trust risk.
- `$8-18` / `Rp 130K-290K`: entry value zone; Xiaomi/Baseus/SANAG-style competition.
- `$18-35` / `Rp 290K-560K`: mid-tier brand battlefield; useful anchor range for JBL Go 3, Sony XB100, Edifier, and similar products.
- `$35+` / `Rp 560K+`: mid/high tier; lower volume, stronger brand expectations.

### Earbuds / Headphones

Recommended fields:
- driver_size
- anc_mode
- transparency_mode
- battery_life_buds
- battery_life_total
- codec_support
- bluetooth_version
- water_resistance
- latency_mode
- app_features
- mic_count
- charging_case
- weight

### Cables / Chargers / Hubs

Recommended fields:
- max_power_w
- protocol_support
- port_mix
- cable_length
- chipset
- thermal_claims
- certification
- enclosure_material
- dimensions
- weight

## Normalization Rules

- Preserve original values and units in `*_original` when parsing is uncertain.
- Convert only when safe: ounces/pounds to grams, centimeters/mm to mm, hours to numeric hours, watts to numeric W.
- Store `+` sales estimates as lower-bound numbers plus a `is_lower_bound` flag.
- Treat `/`, `?`, blank cells, and marketing placeholders as missing unless context proves otherwise.
- Do not collapse listing-level sales and ASIN-level sales. Listing may aggregate variants; ASIN is product-specific.
- Keep brand casing normalized for grouping, but preserve display name in outputs.
- Preserve local currency and converted USD side by side when both appear in a source.
- Keep official claims, review complaints, and analysis inferences as separate evidence types.
- For local-language keywords, store original phrase, translation, sentiment, and product implication instead of replacing the original phrase.

## Minimum Viable Matrix

For a lightweight competitor scan, require at least:
- product_name
- brand
- marketplace_id or source_url
- street_price
- listing_monthly_sales or category_rank
- category-specific hero specs
- at least one differentiator or feature claim
- source/country/date

If these are missing, produce a data-gap list before giving recommendations.
