
from tkinter import *
from tkinter import ttk, messagebox, filedialog

from datetime import datetime
import sqlite3
import time

from monitor import get_system_info, get_device_info

from diagnostics import (
    check_cpu,
    check_ram,
    check_disk,
    get_overall_health
)

from processes import get_processes

from database import (
    initialize_database,
    save_record,
    get_history,
    get_statistics,
    clear_history,
    export_history_csv
)

from reports import generate_report

from config import (
    load_settings,
    save_settings,
    DEFAULT_SETTINGS,
    APP_DIR
)


# ==============================
# APPLICATION INITIALISATION
# ==============================

settings = load_settings()

initialize_database()

stats = get_system_info()

device = get_device_info()

latest_processes = []

last_log_time = time.monotonic()

sort_column = "cpu"

descending = True

current_page = "Dashboard"


# ==============================
# COLOUR PALETTE
# ==============================

BG = "#101827"
SIDEBAR = "#182233"
CARD = "#1e293b"
BLUE = "#2563eb"
WHITE = "#ffffff"
MUTED = "#94a3b8"

status_colors = {
    "Normal": "#4ade80",
    "Warning": "#fbbf24",
    "Critical": "#f87171"
}


# ==============================
# MAIN WINDOW
# ==============================

root = Tk()

root.title("SysGuard - System Diagnostics")

root.geometry("1150x800")

root.minsize(1000, 740)

root.configure(bg=BG)

root.resizable(True, True)


# ==============================
# TTK STYLING
# ==============================

style = ttk.Style(root)

style.theme_use("clam")

style.configure(
    "SysGuard.Treeview",
    background=CARD,
    foreground=WHITE,
    fieldbackground=CARD,
    rowheight=30,
    font=("Segoe UI", 10),
    borderwidth=0
)

style.configure(
    "SysGuard.Treeview.Heading",
    background="#334155",
    foreground=WHITE,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    padding=8
)

style.map(
    "SysGuard.Treeview",
    background=[("selected", BLUE)],
    foreground=[("selected", WHITE)]
)

style.configure(
    "SysGuard.Vertical.TScrollbar",
    background="#64748b",
    troughcolor=SIDEBAR,
    arrowcolor=WHITE,
    bordercolor=SIDEBAR
)

style.configure(
    "CPU.Horizontal.TProgressbar",
    background="#60a5fa",
    troughcolor=SIDEBAR
)

style.configure(
    "RAM.Horizontal.TProgressbar",
    background="#34d399",
    troughcolor=SIDEBAR
)

style.configure(
    "Disk.Horizontal.TProgressbar",
    background="#f472b6",
    troughcolor=SIDEBAR
)


# ==============================
# REUSABLE BUTTON FUNCTION
# ==============================

def create_button(parent, text, command, color=BLUE):

    button = Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief=FLAT,
        bd=0,
        padx=14,
        pady=9,
        cursor="hand2",
        activebackground="#475569",
        activeforeground=WHITE
    )

    return button


# ==============================
# SIDEBAR
# ==============================

sidebar = Frame(
    root,
    bg=SIDEBAR,
    width=200
)

sidebar.pack(side=LEFT, fill=Y)

sidebar.pack_propagate(False)

sidebar_title = Label(
    sidebar,
    text="SysGuard",
    font=("Segoe UI", 23, "bold"),
    fg="#60a5fa",
    bg=SIDEBAR
)

sidebar_title.pack(pady=(25, 5))

sidebar_subtitle = Label(
    sidebar,
    text="System Diagnostics",
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=SIDEBAR
)

sidebar_subtitle.pack(pady=(0, 25))

version_label = Label(
    sidebar,
    text="Version 1.0",
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=SIDEBAR
)

version_label.pack(side=BOTTOM, pady=20)


# ==============================
# MAIN CONTENT AREA
# ==============================

main_frame = Frame(root, bg=BG)

main_frame.pack(
    side=RIGHT,
    fill=BOTH,
    expand=True
)

main_label = Label(
    main_frame,
    text="Dashboard",
    font=("Segoe UI", 26, "bold"),
    bg=BG,
    fg=WHITE
)

main_label.pack(
    anchor=W,
    padx=25,
    pady=(20, 10)
)


# ==============================
# STATUS BAR
# ==============================

status_bar = Frame(
    main_frame,
    bg=SIDEBAR
)

status_bar.pack(side=BOTTOM, fill=X)

status_label = Label(
    status_bar,
    text="System monitoring active",
    font=("Segoe UI", 10),
    fg="#4ade80",
    bg=SIDEBAR
)

status_label.pack(
    side=LEFT,
    padx=15,
    pady=8
)

time_label = Label(
    status_bar,
    text="",
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=SIDEBAR
)

time_label.pack(side=RIGHT, padx=15)


# ==============================
# APPLICATION PAGES
# ==============================

dashboard_frame = Frame(main_frame, bg=BG)

diagnostics_frame = Frame(main_frame, bg=BG)

processes_frame = Frame(main_frame, bg=BG)

history_frame = Frame(main_frame, bg=BG)

settings_frame = Frame(main_frame, bg=BG)

pages = {
    "Dashboard": dashboard_frame,
    "Diagnostics": diagnostics_frame,
    "Processes": processes_frame,
    "History": history_frame,
    "Settings": settings_frame
}

buttons = {}


def handle_click(name):

    global current_page

    current_page = name

    for frame in pages.values():

        frame.pack_forget()

    main_label.configure(text=name)

    pages[name].pack(
        fill=BOTH,
        expand=True
    )

    for button in buttons.values():

        button.configure(bg="#34495e")

    buttons[name].configure(bg=BLUE)

    if name == "History":

        refresh_history()


for button_name in pages:

    button = Button(
        sidebar,
        text=button_name,
        bg="#34495e",
        fg=WHITE,
        font=("Segoe UI", 12),
        bd=0,
        anchor=W,
        cursor="hand2",
        activebackground=BLUE,
        activeforeground=WHITE,
        command=lambda name=button_name: handle_click(name)
    )

    button.pack(
        fill=X,
        padx=15,
        pady=5,
        ipady=8
    )

    buttons[button_name] = button


# ==============================
# DASHBOARD HEALTH BANNER
# ==============================

health_frame = Frame(
    dashboard_frame,
    bg=CARD,
    padx=20,
    pady=12
)

health_frame.pack(
    fill=X,
    padx=25,
    pady=8
)

Label(
    health_frame,
    text="Overall System Health",
    font=("Segoe UI", 12, "bold"),
    fg=MUTED,
    bg=CARD
).pack(anchor=W)

health_label = Label(
    health_frame,
    text=get_overall_health(stats),
    font=("Segoe UI", 20, "bold"),
    fg=status_colors[get_overall_health(stats)],
    bg=CARD
)

health_label.pack(anchor=W)


# ==============================
# DEVICE INFORMATION
# ==============================

device_frame = Frame(
    dashboard_frame,
    bg=CARD,
    padx=20,
    pady=10
)

device_frame.pack(
    fill=X,
    padx=25,
    pady=5
)

Label(
    device_frame,
    text=(
        f"{device['hostname']}  |  "
        f"{device['operating_system']} "
        f"{device['os_version']}  |  "
        f"{device['architecture']}"
    ),
    font=("Segoe UI", 11, "bold"),
    fg=WHITE,
    bg=CARD
).pack(anchor=W)

Label(
    device_frame,
    text=(
        f"Processor: {device['processor']} | "
        f"Logical cores: {device['logical_cores']}"
    ),
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=CARD,
    wraplength=650,
    justify=LEFT
).pack(anchor=W)


# ==============================
# PERFORMANCE CARD FUNCTION
# ==============================

def create_card(
    parent,
    title,
    value,
    details,
    color,
    bar_style
):

    card = Frame(
        parent,
        bg=CARD,
        padx=20,
        pady=10
    )

    card.pack(
        fill=X,
        padx=25,
        pady=6
    )

    title_lbl = Label(
        card,
        text=title,
        font=("Segoe UI", 12, "bold"),
        fg=MUTED,
        bg=CARD
    )

    title_lbl.pack(anchor=W)

    value_lbl = Label(
        card,
        text=f"{value:.1f}%",
        font=("Segoe UI", 22, "bold"),
        fg=color,
        bg=CARD
    )

    value_lbl.pack(anchor=W)

    bar = ttk.Progressbar(
        card,
        orient=HORIZONTAL,
        mode="determinate",
        maximum=100,
        value=value,
        style=bar_style
    )

    bar.pack(fill=X, pady=6)

    details_lbl = Label(
        card,
        text=details,
        font=("Segoe UI", 10),
        fg="#cbd5e1",
        bg=CARD
    )

    details_lbl.pack(anchor=W)

    return {
        "card": card,
        "value": value_lbl,
        "bar": bar,
        "details": details_lbl
    }


# ==============================
# DASHBOARD CARDS
# ==============================

cpu_card = create_card(
    dashboard_frame,
    "CPU Usage",
    stats["cpu_usage"],
    f"Physical Cores: {stats['cpu_cores']}",
    "#60a5fa",
    "CPU.Horizontal.TProgressbar"
)

ram_card = create_card(
    dashboard_frame,
    "RAM Usage",
    stats["ram_percent"],
    (
        f"{stats['ram_used_gb']} GiB / "
        f"{stats['ram_total_gb']} GiB"
    ),
    "#34d399",
    "RAM.Horizontal.TProgressbar"
)

disk_card = create_card(
    dashboard_frame,
    "System Drive Usage",
    stats["disk_percent"],
    (
        f"{stats['disk_used_gb']} GiB / "
        f"{stats['disk_total_gb']} GiB"
    ),
    "#f472b6",
    "Disk.Horizontal.TProgressbar"
)


# ==============================
# DIAGNOSTIC CARD FUNCTION
# ==============================

def create_diagnostic_card(parent, title, result):

    card = Frame(
        parent,
        bg=CARD,
        padx=20,
        pady=12
    )

    card.pack(
        fill=X,
        padx=25,
        pady=8
    )

    Label(
        card,
        text=title,
        font=("Segoe UI", 14, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(anchor=W)

    status_lbl = Label(
        card,
        text=result["status"],
        font=("Segoe UI", 18, "bold"),
        fg=status_colors[result["status"]],
        bg=CARD
    )

    status_lbl.pack(anchor=W, pady=5)

    message_lbl = Label(
        card,
        text=result["message"],
        font=("Segoe UI", 11),
        fg=WHITE,
        bg=CARD
    )

    message_lbl.pack(anchor=W)

    recommendation_lbl = Label(
        card,
        text=result["recommendation"],
        font=("Segoe UI", 10),
        fg=MUTED,
        bg=CARD,
        wraplength=650,
        justify=LEFT
    )

    recommendation_lbl.pack(anchor=W, pady=5)

    return {
        "status": status_lbl,
        "message": message_lbl,
        "recommendation": recommendation_lbl
    }


# ==============================
# DIAGNOSTIC REPORT EXPORT
# ==============================

def export_report():

    filename = filedialog.asksaveasfilename(
        title="Export Diagnostic Report",
        defaultextension=".txt",
        initialfile=(
            f"SysGuard_Report_"
            f"{datetime.now():%Y%m%d_%H%M%S}.txt"
        ),
        filetypes=[
            ("Text Files", "*.txt")
        ]
    )

    if not filename:

        return

    try:

        generate_report(
            filename,
            stats,
            latest_processes
        )

        messagebox.showinfo(
            "Report Exported",
            f"Diagnostic report saved successfully.\n\n"
            f"{filename}"
        )

    except Exception as error:

        messagebox.showerror(
            "Export Failed",
            str(error)
        )


diagnostic_toolbar = Frame(
    diagnostics_frame,
    bg=BG
)

diagnostic_toolbar.pack(
    fill=X,
    padx=25,
    pady=5
)

create_button(
    diagnostic_toolbar,
    "Export Diagnostic Report",
    export_report
).pack(side=RIGHT)


# ==============================
# DIAGNOSTIC CARDS
# ==============================

cpu_diagnostic = create_diagnostic_card(
    diagnostics_frame,
    "CPU Health",
    check_cpu(stats["cpu_usage"])
)

ram_diagnostic = create_diagnostic_card(
    diagnostics_frame,
    "Memory Health",
    check_ram(stats["ram_percent"])
)

disk_diagnostic = create_diagnostic_card(
    diagnostics_frame,
    "Storage Health",
    check_disk(stats["disk_percent"])
)


# ==============================
# UPDATE CARD FUNCTIONS
# ==============================

def update_performance_card(card, value, details):

    card["value"].configure(
        text=f"{value:.1f}%"
    )

    card["bar"]["value"] = value

    card["details"].configure(
        text=details
    )


def update_diagnostic_card(card, result):

    card["status"].configure(
        text=result["status"],
        fg=status_colors[result["status"]]
    )

    card["message"].configure(
        text=result["message"]
    )

    card["recommendation"].configure(
        text=result["recommendation"]
    )


# ==============================
# REUSABLE TABLE FUNCTION
# ==============================

def create_table(parent, columns, headings, widths):

    container = Frame(parent, bg=BG)

    container.pack(
        fill=BOTH,
        expand=True,
        padx=25,
        pady=10
    )

    table = ttk.Treeview(
        container,
        columns=columns,
        show="headings",
        style="SysGuard.Treeview"
    )

    for column, heading, width in zip(
        columns,
        headings,
        widths
    ):

        table.heading(
            column,
            text=heading
        )

        table.column(
            column,
            width=width,
            minwidth=60
        )

    scrollbar = ttk.Scrollbar(
        container,
        orient=VERTICAL,
        command=table.yview,
        style="SysGuard.Vertical.TScrollbar"
    )

    table.configure(
        yscrollcommand=scrollbar.set
    )

    scrollbar.pack(
        side=RIGHT,
        fill=Y
    )

    table.pack(
        side=LEFT,
        fill=BOTH,
        expand=True
    )

    table.tag_configure(
        "even",
        background=CARD
    )

    table.tag_configure(
        "odd",
        background=SIDEBAR
    )

    table.tag_configure(
        "high_cpu",
        foreground="#f87171"
    )

    return table


# ==============================
# PROCESS SEARCH BAR
# ==============================

search_var = StringVar(value="")

search_frame = Frame(
    processes_frame,
    bg=BG
)

search_frame.pack(
    fill=X,
    padx=25,
    pady=10
)

Label(
    search_frame,
    text="Search Process:",
    font=("Segoe UI", 11, "bold"),
    fg=MUTED,
    bg=BG
).pack(side=LEFT, padx=(0, 10))

search_entry = Entry(
    search_frame,
    textvariable=search_var,
    font=("Segoe UI", 12),
    bg=CARD,
    fg=WHITE,
    insertbackground=WHITE,
    relief=FLAT
)

search_entry.pack(
    side=LEFT,
    fill=X,
    expand=True,
    ipady=8
)

process_count_label = Label(
    processes_frame,
    text="Running processes: 0",
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=BG
)

process_count_label.pack(
    anchor=W,
    padx=25
)


# ==============================
# PROCESS TABLE
# ==============================

process_table = create_table(
    processes_frame,
    ("pid", "name", "cpu", "memory"),
    ("PID", "Process Name", "CPU (%)", "RAM (MiB)"),
    (80, 250, 110, 130)
)


def change_sort(column):

    global sort_column, descending

    if sort_column == column:

        descending = not descending

    else:

        sort_column = column

        descending = column != "name"

    display_processes()


process_headings = {
    "pid": "PID",
    "name": "Process Name",
    "cpu": "CPU (%)",
    "memory": "RAM (MiB)"
}


for column, heading in process_headings.items():

    process_table.heading(
        column,
        text=heading,
        command=lambda col=column: change_sort(col)
    )


# ==============================
# DISPLAY RUNNING PROCESSES
# ==============================

def display_processes():

    selected_items = process_table.selection()

    scroll_position = process_table.yview()[0]

    search_text = search_var.get().strip().lower()

    processes = latest_processes.copy()

    if sort_column == "name":

        processes.sort(
            key=lambda p: p["name"].lower(),
            reverse=descending
        )

    else:

        processes.sort(
            key=lambda p: p[sort_column],
            reverse=descending
        )

    for column, heading in process_headings.items():

        arrow = ""

        if column == sort_column:

            arrow = " ▼" if descending else " ▲"

        process_table.heading(
            column,
            text=heading + arrow
        )

    for item in process_table.get_children():

        process_table.delete(item)

    row_index = 0

    for process in processes:

        if (
            search_text in process["name"].lower()
            or search_text in str(process["pid"])
        ):

            tags = [
                "even" if row_index % 2 == 0 else "odd"
            ]

            if process["cpu"] >= 50:

                tags.append("high_cpu")

            process_table.insert(
                "",
                END,
                iid=str(process["pid"]),
                values=(
                    process["pid"],
                    process["name"],
                    f"{process['cpu']:.1f}",
                    f"{process['memory']:.2f}"
                ),
                tags=tuple(tags)
            )

            row_index += 1

    for item in selected_items:

        if process_table.exists(item):

            process_table.selection_add(item)

    process_table.yview_moveto(scroll_position)

    process_count_label.configure(
        text=(
            f"Showing {row_index} of "
            f"{len(latest_processes)} processes"
        )
    )


def refresh_processes():

    global latest_processes

    try:

        latest_processes = get_processes()

        display_processes()

    except Exception as error:

        status_label.configure(
            text=f"Process monitoring error: {error}",
            fg="#f87171"
        )

    finally:

        root.after(
            settings["process_interval"] * 1000,
            refresh_processes
        )


# Instant search without creating another timer

search_var.trace_add(
    "write",
    lambda *_: display_processes()
)


# ==============================
# HISTORY SUMMARY
# ==============================

history_summary = Frame(
    history_frame,
    bg=CARD,
    padx=15,
    pady=15
)

history_summary.pack(
    fill=X,
    padx=25,
    pady=10
)

summary_label = Label(
    history_summary,
    text="No historical data",
    font=("Segoe UI", 11, "bold"),
    fg=WHITE,
    bg=CARD,
    justify=LEFT
)

summary_label.pack(anchor=W)


# ==============================
# HISTORY FUNCTIONS
# ==============================

def refresh_history():

    try:

        records = get_history()

        statistics = get_statistics()

        summary_label.configure(
            text=(
                f"Total Records: {statistics['records']}\n"
                f"Average CPU: "
                f"{statistics['average_cpu']}%   |   "
                f"Average RAM: "
                f"{statistics['average_ram']}%   |   "
                f"Average Disk: "
                f"{statistics['average_disk']}%"
            )
        )

        for item in history_table.get_children():

            history_table.delete(item)

        for index, record in enumerate(records):

            tag = "even" if index % 2 == 0 else "odd"

            history_table.insert(
                "",
                END,
                values=record,
                tags=(tag, record[4])
            )

    except sqlite3.Error as error:

        status_label.configure(
            text=f"History error: {error}",
            fg="#f87171"
        )


def save_snapshot():

    try:

        save_record(
            stats,
            get_overall_health(stats)
        )

        refresh_history()

        messagebox.showinfo(
            "Snapshot Saved",
            "Current system performance has been recorded."
        )

    except sqlite3.Error as error:

        messagebox.showerror(
            "Database Error",
            str(error)
        )


def export_csv():

    filename = filedialog.asksaveasfilename(
        title="Export Monitoring History",
        defaultextension=".csv",
        initialfile="SysGuard_History.csv",
        filetypes=[
            ("CSV Files", "*.csv")
        ]
    )

    if not filename:

        return

    try:

        export_history_csv(filename)

        messagebox.showinfo(
            "Export Successful",
            f"History saved to:\n{filename}"
        )

    except Exception as error:

        messagebox.showerror(
            "Export Failed",
            str(error)
        )


def delete_history():

    confirmed = messagebox.askyesno(
        "Delete History",
        "Delete all recorded monitoring history?\n\n"
        "This action cannot be undone."
    )

    if not confirmed:

        return

    try:

        clear_history()

        refresh_history()

    except sqlite3.Error as error:

        messagebox.showerror(
            "Database Error",
            str(error)
        )


# ==============================
# HISTORY TOOLBAR
# ==============================

history_toolbar = Frame(
    history_frame,
    bg=BG
)

history_toolbar.pack(
    fill=X,
    padx=25,
    pady=5
)

create_button(
    history_toolbar,
    "Save Snapshot",
    save_snapshot
).pack(side=LEFT, padx=(0, 6))

create_button(
    history_toolbar,
    "Refresh",
    refresh_history,
    "#334155"
).pack(side=LEFT, padx=6)

create_button(
    history_toolbar,
    "Export CSV",
    export_csv,
    "#047857"
).pack(side=LEFT, padx=6)

create_button(
    history_toolbar,
    "Clear History",
    delete_history,
    "#b91c1c"
).pack(side=RIGHT)


Label(
    history_frame,
    text="Showing the latest 500 records.",
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=BG
).pack(anchor=W, padx=25)


# ==============================
# HISTORY TABLE
# ==============================

history_table = create_table(
    history_frame,
    ("timestamp", "cpu", "ram", "disk", "health"),
    ("Timestamp", "CPU (%)", "RAM (%)", "Disk (%)", "Health"),
    (190, 95, 95, 95, 110)
)

for health, color in status_colors.items():

    history_table.tag_configure(
        health,
        foreground=color
    )


# ==============================
# SETTINGS VARIABLES
# ==============================

refresh_var = StringVar(
    value=str(settings["refresh_interval"])
)

process_interval_var = StringVar(
    value=str(settings["process_interval"])
)

logging_interval_var = StringVar(
    value=str(settings["logging_interval"])
)

auto_logging_var = BooleanVar(
    value=settings["auto_logging"]
)


# ==============================
# SETTINGS CARD
# ==============================

settings_card = Frame(
    settings_frame,
    bg=CARD,
    padx=20,
    pady=20
)

settings_card.pack(
    fill=X,
    padx=25,
    pady=10
)

Label(
    settings_card,
    text="Monitoring Preferences",
    font=("Segoe UI", 16, "bold"),
    fg=WHITE,
    bg=CARD
).pack(anchor=W, pady=(0, 15))


def create_setting_row(
    parent,
    title,
    description,
    variable,
    minimum,
    maximum
):

    row = Frame(parent, bg=CARD)

    row.pack(fill=X, pady=12)

    text_frame = Frame(row, bg=CARD)

    text_frame.pack(
        side=LEFT,
        fill=X,
        expand=True
    )

    Label(
        text_frame,
        text=title,
        font=("Segoe UI", 11, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(anchor=W)

    Label(
        text_frame,
        text=description,
        font=("Segoe UI", 10),
        fg=MUTED,
        bg=CARD
    ).pack(anchor=W)

    spinbox = Spinbox(
        row,
        from_=minimum,
        to=maximum,
        textvariable=variable,
        width=8,
        font=("Segoe UI", 12),
        bg=SIDEBAR,
        fg=WHITE,
        insertbackground=WHITE,
        buttonbackground="#334155",
        relief=FLAT
    )

    spinbox.pack(side=RIGHT, ipady=5)


create_setting_row(
    settings_card,
    "Dashboard Refresh Interval",
    "Seconds between system performance updates.",
    refresh_var,
    1,
    60
)

create_setting_row(
    settings_card,
    "Process Refresh Interval",
    "Seconds between running process updates.",
    process_interval_var,
    1,
    60
)

create_setting_row(
    settings_card,
    "History Logging Interval",
    "Seconds between automatic database records.",
    logging_interval_var,
    10,
    3600
)


auto_logging_checkbox = Checkbutton(
    settings_card,
    text="Enable automatic performance logging",
    variable=auto_logging_var,
    font=("Segoe UI", 11),
    bg=CARD,
    fg=WHITE,
    selectcolor=SIDEBAR,
    activebackground=CARD,
    activeforeground=WHITE
)

auto_logging_checkbox.pack(
    anchor=W,
    pady=15
)


# ==============================
# SAVE SETTINGS
# ==============================

def apply_settings():

    global settings, last_log_time

    try:

        refresh = int(refresh_var.get())

        process_interval = int(
            process_interval_var.get()
        )

        logging_interval = int(
            logging_interval_var.get()
        )

        if not 1 <= refresh <= 60:

            raise ValueError(
                "Dashboard interval must be 1-60 seconds."
            )

        if not 1 <= process_interval <= 60:

            raise ValueError(
                "Process interval must be 1-60 seconds."
            )

        if not 10 <= logging_interval <= 3600:

            raise ValueError(
                "Logging interval must be 10-3600 seconds."
            )

        new_settings = {
            "refresh_interval": refresh,
            "process_interval": process_interval,
            "logging_interval": logging_interval,
            "auto_logging": auto_logging_var.get()
        }

        save_settings(new_settings)

        settings = new_settings

        last_log_time = time.monotonic()

        messagebox.showinfo(
            "Settings Saved",
            "Your preferences have been saved."
        )

    except (ValueError, OSError) as error:

        messagebox.showerror(
            "Settings Error",
            str(error)
        )


def reset_settings():

    refresh_var.set(
        str(DEFAULT_SETTINGS["refresh_interval"])
    )

    process_interval_var.set(
        str(DEFAULT_SETTINGS["process_interval"])
    )

    logging_interval_var.set(
        str(DEFAULT_SETTINGS["logging_interval"])
    )

    auto_logging_var.set(
        DEFAULT_SETTINGS["auto_logging"]
    )

    apply_settings()


settings_toolbar = Frame(
    settings_card,
    bg=CARD
)

settings_toolbar.pack(
    fill=X,
    pady=10
)

create_button(
    settings_toolbar,
    "Save Settings",
    apply_settings
).pack(side=LEFT)

create_button(
    settings_toolbar,
    "Restore Defaults",
    reset_settings,
    "#475569"
).pack(side=LEFT, padx=10)


# ==============================
# ABOUT SECTION
# ==============================

about_card = Frame(
    settings_frame,
    bg=CARD,
    padx=20,
    pady=20
)

about_card.pack(
    fill=X,
    padx=25,
    pady=10
)

Label(
    about_card,
    text="About SysGuard",
    font=("Segoe UI", 15, "bold"),
    fg=WHITE,
    bg=CARD
).pack(anchor=W)

Label(
    about_card,
    text=(
        "Version 1.0\n"
        "Desktop System Monitoring and Diagnostics\n"
        "Developed by Shrey Soral\n\n"
        "Built using Python, Tkinter, psutil and SQLite."
    ),
    font=("Segoe UI", 11),
    fg=MUTED,
    bg=CARD,
    justify=LEFT
).pack(anchor=W, pady=10)

Label(
    about_card,
    text=f"Local data directory:\n{APP_DIR}",
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=CARD,
    justify=LEFT,
    wraplength=650
).pack(anchor=W)


# ==============================
# AUTOMATIC HISTORY LOGGING
# ==============================

def automatic_logging():

    global last_log_time

    try:

        elapsed = time.monotonic() - last_log_time

        if (
            settings["auto_logging"]
            and elapsed >= settings["logging_interval"]
        ):

            save_record(
                stats,
                get_overall_health(stats)
            )

            last_log_time = time.monotonic()

            if current_page == "History":

                refresh_history()

    except sqlite3.Error as error:

        status_label.configure(
            text=f"Logging error: {error}",
            fg="#f87171"
        )

        last_log_time = time.monotonic()

    finally:

        root.after(1000, automatic_logging)


# ==============================
# REAL-TIME SYSTEM MONITORING
# ==============================

def update_stats():

    global stats

    try:

        stats = get_system_info()

        health = get_overall_health(stats)

        health_label.configure(
            text=health,
            fg=status_colors[health]
        )

        update_performance_card(
            cpu_card,
            stats["cpu_usage"],
            f"Physical Cores: {stats['cpu_cores']}"
        )

        update_performance_card(
            ram_card,
            stats["ram_percent"],
            (
                f"{stats['ram_used_gb']} GiB / "
                f"{stats['ram_total_gb']} GiB"
            )
        )

        update_performance_card(
            disk_card,
            stats["disk_percent"],
            (
                f"{stats['disk_used_gb']} GiB / "
                f"{stats['disk_total_gb']} GiB"
            )
        )

        update_diagnostic_card(
            cpu_diagnostic,
            check_cpu(stats["cpu_usage"])
        )

        update_diagnostic_card(
            ram_diagnostic,
            check_ram(stats["ram_percent"])
        )

        update_diagnostic_card(
            disk_diagnostic,
            check_disk(stats["disk_percent"])
        )

        status_label.configure(
            text=(
                "Monitoring active | "
                f"Logging: "
                f"{'ON' if settings['auto_logging'] else 'OFF'}"
            ),
            fg="#4ade80"
        )

        time_label.configure(
            text=(
                f"Last updated: "
                f"{datetime.now():%H:%M:%S}"
            )
        )

    except Exception as error:

        status_label.configure(
            text=f"Monitoring error: {error}",
            fg="#f87171"
        )

    finally:

        root.after(
            settings["refresh_interval"] * 1000,
            update_stats
        )


# ==============================
# START APPLICATION
# ==============================

handle_click("Dashboard")

root.after(1000, update_stats)

refresh_processes()

root.after(1000, automatic_logging)

root.mainloop()
