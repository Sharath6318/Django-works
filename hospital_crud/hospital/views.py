from django.shortcuts import render
from django.views.generic import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.http import JsonResponse

from json import loads

from hospital.models import Hospital

@method_decorator(csrf_exempt, name="dispatch")
class HospitalCreateListView(View):

    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        Hospital.objects.create(**data)

        return JsonResponse({"data" : data, "status" : "Ok"})
    
    def get(self, request, *args, **kwargs):

        data_object = Hospital.objects.all()

        if 'location' in request.GET:

            search_location = request.GET.get('location')

            data_object = data_object.filter(location = search_location)

        if 'department' in request.GET:

            search_department = request.GET.get('department')

            data_object = data_object.filter(department = search_department)

        if 'available_beds_gt' in request.GET:

            search_avialble_bed = int(request.GET.get("available_beds_gt"))

            data_object = data_object.filter(avilable_bed__gt =  search_avialble_bed)

        if 'is_emergency' in request.GET:

            search_val = request.GET.get('is_emergency')

            data_object = data_object.filter(is_emergency = search_val)

        res = list(data_object.values())

        return JsonResponse({"data" : res, "status" : "200 ok"})
    
@method_decorator(csrf_exempt, name="dispatch") 
class HospitalRetriveUpdateListView(View):

    def get(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        data_object = Hospital.objects.get(id = id)

        res = {
                "id" : data_object.id,
                "name" : data_object.name,
                "location" : data_object.location,
                "department" :data_object.department,
                "docotor_incharge" :data_object.docotor_incharge,
                "total_bed" : data_object.total_bed,
                "avilable_bed" :data_object.avilable_bed,
                "contact_number" :data_object.contact_number,
                "is_emergency" :data_object.is_emergency
            }
        
        return JsonResponse({"data" : res, "status" : "200 Ok"})
    
    def put(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        data = loads(request.body)

        Hospital.objects.filter(id = id).update(**data)

        data_object = Hospital.objects.filter(id = id)

        res = list(data_object.values())    

        return JsonResponse({"data" : res, "status" : "200 ok"})
    
    def delete(self, request, *args, **kwargs):

        id = kwargs.get("pk")

        data_object = Hospital.objects.filter(id = id)

        val = list(data_object.values())

        Hospital.objects.filter(id = id).delete()

        return JsonResponse({"data" : val, "msg" : "deleted", "status" : "200 ok"})

    
