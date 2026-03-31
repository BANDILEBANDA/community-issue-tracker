from django.shortcuts import render

def assistant_view(request):
    result = None

    if request.method == 'POST':
        problem = request.POST.get('problem')

        if problem:
            text = problem.lower()

            if "pothole" in text or "road" in text:
                result = "This is a road issue. You should report it as a Pothole. Estimated fix time: 3-5 days."
            elif "water" in text or "leak" in text:
                result = "This looks like a water leak. Report immediately to prevent damage. Priority: HIGH."
            elif "electricity" in text or "power" in text:
                result = "Electricity fault detected. Avoid the area and report urgently. Priority: CRITICAL."
            elif "garbage" in text or "waste" in text:
                result = "Garbage issue detected. Report under sanitation services."
            else:
                result = "We could not fully detect the issue. Please provide more details."

    return render(request, 'assistant.html', {'result': result})