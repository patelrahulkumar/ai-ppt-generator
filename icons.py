def get_icon(keyword):
    keyword = keyword.lower()

    if "learning" in keyword:
        return "🎓"
    elif "data" in keyword:
        return "📊"
    elif "process" in keyword:
        return "⚙️"
    else:
        return "💡"