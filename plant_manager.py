from database import (
    add_plant,
    get_plants,
    delete_plant,
    water_plant,
    fertilize_plant,
    get_care_history,
    save_diagnostic,
    get_diagnostic_history,
    delete_diagnostic,
    clear_all_diagnostics,
    get_user_settings,
    update_user_settings,
    update_plant_reminder_time
)


# ---------------- ADD PLANT ----------------

def create_plant(
    user_id,
    name,
    species,
    location,
    watering_days,
    fertilizer_days,
    reminder_time
):
    add_plant(
        user_id,
        name,
        species,
        location,
        watering_days,
        fertilizer_days,
        reminder_time
    )


# ---------------- GET USER PLANTS ----------------

def get_user_plants(user_id):
    return get_plants(user_id)


# ---------------- DELETE PLANT ----------------

def remove_plant(plant_id, user_id):
    delete_plant(plant_id, user_id)


# ---------------- WATER PLANT ----------------

def water_user_plant(plant_id, user_id):
    water_plant(plant_id, user_id)


# ---------------- FERTILIZE PLANT ----------------

def fertilize_user_plant(plant_id, user_id):
    fertilize_plant(plant_id, user_id)


# ---------------- CARE HISTORY ----------------

def get_plant_history(plant_id):
    return get_care_history(plant_id)

def save_plant_diagnostic(user_id, plant_id, report):
    save_diagnostic(user_id, plant_id, report)


def get_user_diagnostics(user_id, plant_id=None):
    return get_diagnostic_history(user_id, plant_id)


def remove_diagnostic(diagnostic_id, user_id):
    delete_diagnostic(diagnostic_id, user_id)


def clear_user_diagnostics(user_id):
    clear_all_diagnostics(user_id)

def get_settings(user_id):
    return get_user_settings(user_id)


def update_settings(user_id, name, reminders_enabled):
    update_user_settings(
        user_id,
        name,
        reminders_enabled
    )

def update_plant_reminder(plant_id, user_id, reminder_time):
    update_plant_reminder_time(
        plant_id,
        user_id,
        reminder_time
    )