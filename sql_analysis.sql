-- Table Analysis
select count(*) from hire_analysis;
select * from hire_analysis limit 5;

select source ,count(*) as Total_Applications from hire_analysis group by source;
select source ,count(*) as Total_Hired from hire_analysis where hired = "Yes" group by source ;
-- Q1. Which source brings the most hires per 100 applications?
select role_category, source,count(*)  as Total_Applications, 
	sum(case when hired = "yes" then 1 else 0 end) as total_hires,
    round((sum(case when hired='yes' then 1 else 0 end)/ count(*))*100,2) as hire_per_100 
    from hire_analysis  group by role_category,source order by role_category,hire_per_100 desc ;
    
    
-- Q2. Are applicants who finish all 4 steps shortlisted more often than those who do not? By how much?
select case
	when steps_done = 4 then 'completed four steps' 
    else 'completed fewer than four steps'
    end as step_status,
    count(*) as total_applications, 
    sum(case when shortlisted='yes' then 1 else 0 end) as shortlisted ,
    round((sum(case when shortlisted = 'yes' then 1 else 0 end)/ count(*))*100,2) as shortlisting_rate 
    from hire_analysis
    group by 
    case when steps_done = 4 then 'completed four steps' 
    else 'completed fewer than four steps'
    end;
    
-- Q3. How fast do applicants hear back from paid roles compared with unpaid roles, and what share never hear back? 
SELECT
    CASE
        WHEN stipend_inr_month > 0 THEN 'Paid'
        ELSE 'Unpaid'
    END AS stipend_type,

    COUNT(*) AS total_applications,

    COUNT(days_to_first_reply) AS replied,

    SUM(days_to_first_reply IS NULL) AS never_replied,

    ROUND(
        SUM(days_to_first_reply IS NULL) / COUNT(*) * 100, 2
    ) AS no_reply_rate,

    ROUND(AVG(days_to_first_reply), 2) AS average_first_reply,

    MIN(days_to_first_reply) AS fastest_reply,

    MAX(days_to_first_reply) AS slowest_reply

FROM hire_analysis
GROUP BY stipend_type;