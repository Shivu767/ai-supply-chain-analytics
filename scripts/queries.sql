-- ====================================================================
-- PROJECT: AI-Driven Supply Chain Analytics & Process Optimization
-- PURPOSE: Extract supply chain friction points, track velocity, 
--          and flag inventory anomalies across 10,000+ SKU portfolio.
-- ====================================================================

-- STEP 1: Inventory Velocity Segmentation (ABC Analysis)
-- Categorizes SKUs by order volume to prioritize replenishment workflows.
WITH SKU_Velocity AS (
    SELECT 
        sku_id,
        brand_name,
        total_units_ordered,
        PERCENT_RANK() OVER (ORDER BY total_units_ordered DESC) as velocity_rank
    FROM simulated_inventory_data
)
SELECT 
    sku_id,
    brand_name,
    total_units_ordered,
    CASE 
        WHEN velocity_rank <= 0.20 THEN 'High Velocity (Class A)'
        WHEN velocity_rank > 0.20 AND velocity_rank <= 0.50 THEN 'Medium Velocity (Class B)'
        ELSE 'Low Velocity (Class C)'
    END AS operational_priority_class
FROM SKU_Velocity;


-- STEP 2: Stock-Out Risk & Regional Replenishment Alert Pipeline
-- Flags high-velocity items with insufficient days of inventory (DOI) remaining.
SELECT 
    region,
    sku_id,
    brand_name,
    current_stock_level,
    daily_burn_rate,
    (current_stock_level / NULLIF(daily_burn_rate, 0)) AS days_of_inventory_remaining
FROM simulated_inventory_data
WHERE (current_stock_level / NULLIF(daily_burn_rate, 0)) <= 7
  AND total_units_ordered > 500  -- Targets high-impact, fast-moving items
ORDER BY days_of_inventory_remaining ASC;


-- STEP 3: Automated Workflow Anomaly Detection Loop
-- Flags potential handling or data logging errors (e.g., negative stock, 
-- massive processing delays) to eliminate manual auditing.
SELECT 
    order_id,
    sku_id,
    region,
    warehouse_received_date,
    outbound_ship_date,
    DATEDIFF(day, warehouse_received_date, outbound_ship_date) AS fulfillment_processing_days,
    CASE 
        WHEN current_stock_level < 0 THEN 'Data Anomaly: Negative Inventory Balance'
        WHEN DATEDIFF(day, warehouse_received_date, outbound_ship_date) > 5 THEN 'Process Bottleneck: Severe Handling Delay'
        WHEN daily_burn_rate > current_stock_level AND current_stock_level > 0 THEN 'SOP Warning: Critical Under-Replenishment'
        ELSE 'Normal Status'
    END AS operational_anomaly_flag
FROM simulated_inventory_data
WHERE current_stock_level < 0 
   OR DATEDIFF(day, warehouse_received_date, outbound_ship_date) > 5;
