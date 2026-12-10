SELECT 
  CURRENT_DATE() as run_date,
  'NONTECH_WH_01' as warehouse_used,
  COUNT(*) as test_count
FROM ANALYTICS.PUBLIC.rl_ud_burn
LIMIT 10
