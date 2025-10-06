from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse

HIPPAA = (
    ('y','verified'),
    ('n','not verified')    
)

LLAMADA = (
    ('in','inbound'),
    ('out','outbound')    
)


RESULTADOS = (
    ('voi','voicemail left no one was there to answer.'),
    ('comp','complete')    
)

ENROLADO = (
    ('si','Caller confirmed enrollment.'),
    ('no','Caller denied enrollment.')    
)


class Post(models.Model):
    fecha = models.DateTimeField(default=timezone.now)
    usuario_id  = models.CharField(max_length=100,default="")
    telefono  = models.CharField(max_length=12, default="")
    caller_id  = models.CharField(max_length=100,default="")   
    tipo_llamada = models.CharField(choices=LLAMADA, max_length=10, default="")
    hippa = models.CharField(choices=HIPPAA, max_length=15, default="")
    resultado = models.CharField(choices=RESULTADOS, max_length=100, default="")
    enrolado = models.CharField(choices=ENROLADO, max_length=100, default="")
    comentarios = models.TextField(default="Caller understood and had no further quesions.")    
    autor = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.usuario_id
    
    def get_absolute_url(self):
        return reverse('post-detail', kwargs={'pk': self.pk})
    
    def save(self, *args, **kwargs):
        # Construimos el texto de comentarios antes de guardar
        self.comentarios = (
            f"TNA outreach hermosillo our phone number is 525252525ALKDJFLAKJSLKFASJDLFKJAÑLSKJDL \n"
            f"Date: {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"User ID: {self.usuario_id}\n"
            f"Phone number: {self.telefono}\n"
            f"Caller ID: {self.caller_id}\n"
            f"Type of call: {self.get_tipo_llamada_display()}\n"
            f"HIPAA: {self.get_hippa_display()}\n"
            f"Outcome: {self.get_resultado_display()}\n"
            f"Enrollment: {self.get_enrolado_display()}\n"
            f"Extra comments: {self.comentarios}\n"
            f"Autor: {self.autor.username}"
            
        )
        super().save(*args, **kwargs)

    
