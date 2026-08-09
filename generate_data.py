import json
import random

cities = ['徐州', '济南', '青岛', '枣庄', '临沂', '潍坊', '烟台']
jobs = ['前端开发', '数据分析师', 'Python工程师', 'UI设计师', '测试工程师']
skills = ['Vue', 'React', 'Python', 'SQL', 'ECharts', 'Excel', 'Pandas', 'Linux']

data = []
for i in range(200):
    city = random.choice(cities)
    job = random.choice(jobs)
    salary_min = random.randint(3, 15)
    salary_max = salary_min + random.randint(2, 8)
    data.append({
        "id": i,
        "city": city,
        "job": job,
        "salary": f"{salary_min}-{salary_max}K",
        "salary_min": salary_min,
        "salary_max": salary_max,
        "company_size": random.choice(['0-20人', '20-99人', '100-499人', '500人以上']),
        "skills": random.sample(skills, k=random.randint(2, 4)),
        "date": f"2026-0{random.randint(1,8)}-{random.randint(10,28)}"
    })

with open('job_data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"生成 {len(data)} 条数据")