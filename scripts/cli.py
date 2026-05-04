import requests
import argparse

API_URL = "http://127.0.0.1:8000"


# 🧠 DECISION ENGINE
def get_decision(score: int):
    if score >= 60:
        return "🔥 APPLY"
    elif score >= 20:
        return "🟡 REVIEW"
    else:
        return "🔴 IGNORE"


# ➕ ADD JOB
def add_job():
    print("\n🧠 Add Job\n")

    title = input("Title: ")
    company = input("Company: ")
    location = input("Location: ")
    description = input("Description: ")
    source = input("Source: ")
    url = input("URL: ")

    payload = {
        "title": title,
        "company": company,
        "location": location,
        "description": description,
        "source": source,
        "url": url,
    }

    response = requests.post(f"{API_URL}/jobs/", json=payload)

    if response.status_code == 200:
        data = response.json()

        if "message" in data:
            print("\n⚠️ Job already exists")
            print(data["job"])
        else:
            print("\n✅ Job created successfully")
            print(data)
    else:
        print("\n❌ Error creating job")
        print(response.text)


# 📋 LIST JOBS
def list_jobs():
    response = requests.get(f"{API_URL}/jobs/")

    if response.status_code != 200:
        print("❌ Error fetching jobs")
        return

    jobs = response.json()

    print("\n🧠 Jobs:\n")

    for i, job in enumerate(jobs):
        score = job.get("score", 0)
        title = job.get("title", "")
        company = job.get("company", "")

        decision = get_decision(score)
        priority = job.get("priority", "low").upper()

        print(f"[{i}] {decision} [{score}] ({priority}) {title} - {company}")


# 🚀 APPLY JOB
def apply_job():
    print("\n🧠 Jobs disponibles:\n")

    response = requests.get(f"{API_URL}/jobs/")
    if response.status_code != 200:
        print("❌ Error fetching jobs")
        return

    jobs = response.json()

    # 🔥 FILTRAR SOLO BUENOS
    jobs = [j for j in jobs if j["score"] >= 20]

    if not jobs:
        print("No hay jobs válidos")
        return

    for i, job in enumerate(jobs):
        score = job.get("score", 0)
        title = job.get("title", "")
        company = job.get("company", "")

        decision = get_decision(score)
        priority = job.get("priority", "low").upper()

        print(f"[{i}] {decision} [{score}] ({priority}) {title} - {company}")

    print()  # ✅ fuera del loop

    selected = input("Selecciona el número del job: ")

    try:
        index = int(selected)
        job = jobs[index]
    except:
        print("❌ Selección inválida")
        return

    score = job["score"]

    # ⚠️ SEGURIDAD EXTRA
    if score < 20:
        confirm = input("⚠️ Este job es de baja calidad. ¿Seguro? (y/n): ")
        if confirm.lower() != "y":
            return

    print(f"\n🚀 Aplicando a: {job['title']} en {job['company']}\n")

    channel = input("Canal (linkedin / website / recruiter): ")
    notes = input("Notas: ")

    payload = {
        "job_id": job["id"],
        "channel": channel,
        "notes": notes
    }

    response = requests.post(f"{API_URL}/applications/", json=payload)

    if response.status_code == 200:
        print("\n✅ Application creada")
        print(response.json())
    else:
        print("\n❌ Error creando application")
        print(response.text)


# 📋 LIST APPLICATIONS
def list_applications():
    response = requests.get(f"{API_URL}/applications/")

    if response.status_code != 200:
        print("❌ Error fetching applications")
        return

    apps = response.json()

    print("\n📋 Applications:\n")

    for app in apps:
        print(f"[{app['status']}] job_id={app['job_id']} | {app['channel']} | {app['notes']}")


# 🧠 MAIN
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command")

    args = parser.parse_args()

    if args.command == "add-job":
        add_job()
    elif args.command == "list-jobs":
        list_jobs()
    elif args.command == "apply-job":
        apply_job()
    elif args.command == "list-applications":
        list_applications()
    else:
        print("Unknown command")


if __name__ == "__main__":
    main()