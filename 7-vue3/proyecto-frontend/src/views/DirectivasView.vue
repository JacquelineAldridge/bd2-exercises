<script setup>
import { ref } from 'vue'
const nombre = ref("")
const aceptaTerminos = ref(false)
const color = ref("primary")
const cambiarColor = () => {
    color.value = "warning"
}
const estaActivo = ref(false)
const usuarios = [
    { id: 1, nombre: "Ana" },
    { id: 2, nombre: "Juan" },
    { id: 3, nombre: "Camila" }
]

const productos = [
    { id: 1, nombre: "Laptop", precio: 620000 },
    { id: 2, nombre: "Mouse", precio: 15000 },
    { id: 3, nombre: "Teclado", precio: 8000 }
]
const tarea = ref("")
const tareas = ref([])
const contador_doble_click = ref(0)
const mouse = ref(false)
const mensaje = ref("")

const colorSelect = ref("green")
const opcionSeleccionada = ref("")
const coloresPorAnimal = {
    Perro: 'amber-lighten-4',
    Gato: '#8e8e4e',
    Panda: 'red',
    Reno: 'purple-lighten-4',
    Ornitorrinco: 'pink-darken-4'
}
</script>
<template>
    <v-container>
        <input v-model="nombre" />
        <p> Estas escribiendo {{ nombre }}</p>

        <input type="checkbox" v-model="aceptaTerminos"> Acepta los términos?
        <p> Aceptaste los términos? {{ aceptaTerminos ? 'Sí' : 'No' }}</p>
    </v-container>
    <v-btn :color="color" variant="tonal" @click="cambiarColor"> Click para cambiar el color </v-btn>

    <div class="mx-5">
        <v-text-field label="Ingrese un color" v-model="color"> </v-text-field>
        <v-btn :color="color"> Botón</v-btn>
    </div>

    <div v-if="estaActivo">
        El usuario esta activo
    </div>
    <div v-else>
        El usuario no esta activo
    </div>


    <div v-show="estaActivo">
        El usuario esta activo
    </div>
    <div v-show="!estaActivo">
        El usuario no esta activo
    </div>

    <ul>
        <li v-for="usuario in usuarios" :key="id"> {{ usuario.nombre }}</li>
    </ul>
    <v-container>
        <v-card class="mx-auto mb-3" v-for="producto in productos" :key="producto.id" rounded>
            <v-card-title class="bg-black"> {{ producto.nombre }} </v-card-title>
            <v-card-text class="py-4"> {{ producto.precio }}</v-card-text>
        </v-card>
    </v-container>

    <v-container>
        <v-row>
            <v-col v-for="producto in productos" cols="4" :key="producto.id"> {{ producto.nombre }} </v-col>
        </v-row>
    </v-container>

    <!-- Ejercicio 1: Lista de tareas simple
        Crea una aplicación que permita agregar tareas a una lista. <br>

        Requisitos:<br>
        1. Un campo de texto donde el usuario escriba el nombre de la tarea.<br>
        2. Un botón Agregar que añada la tarea a la lista y limpie el campo de texto.<br>
        3. Las tareas agregadas se muestran como una lista en pantalla.<br>
        4. Si todavía no hay tareas, se muestra el mensaje "No hay tareas aún." en lugar de la lista.<br>

        5. Añadir los eventos de teclado: enter para añadir a la lista y esc para eliminar el contenido
        6. Colores por cantidad de tareas
        Utiliza el componente v-list -->

    <v-container>
        <h2> Lista de tareas</h2>
        <v-text-field label="Nueva Tarea" v-model="tarea" />
        <v-btn color="primary" variant="outlined" @click="tareas.push(tarea); tarea = ''"> Agregar </v-btn>


        <p v-if="tareas.length === 0"> No hay tareas guardadas </p>
        <v-list v-else>
            <v-list-subheader class="bg-red-lighten-4"> Mis tareas</v-list-subheader>
            <v-list-item v-for="task in tareas" :key="task" :title="task"> </v-list-item>
        </v-list>
    </v-container>
    <v-container>
        <v-btn @dblclick="contador_doble_click++" variant="outlined" color="warning">
            Haz doble click! ({{ contador_doble_click }})
        </v-btn> <br>
        <v-btn variant="tonal" :color="mouse ? 'red' : 'green'" @mouseover="mouse = true" @mouseleave="mouse = false">
            Pasa el mouse por aqui! ({{ mouse }})
        </v-btn>

        <br>
        <v-text-field label="Campo que guarda al escribir" @keyup="mensaje = $event.target.value">
        </v-text-field>
        <v-text-field label="Campo que guarda al presionar enter" @keyup.enter="mensaje = $event.target.value"
            @keyup.esc="mensaje = ''">
        </v-text-field>
        <div>{{ mensaje }} </div>


        <v-select label="Selecciona una opción" 
            :items="['Perro', 'Gato', 'Panda', 'Reno', 'Ornitorrinco']"
            :bg-color="colorSelect" v-model="opcionSeleccionada" 
            @update:model-value="colorSelect = coloresPorAnimal[$event]">
        </v-select>
        <p>Seleccionaste {{ opcionSeleccionada }}</p>
    </v-container>


    <v-container>
        <h2> Lista de tareas</h2>
        <v-text-field label="Nueva Tarea" v-model="tarea"
         @keyup.enter="tareas.push(tarea)" @keyup.esc = "tarea=''"/>


        <p v-if="tareas.length === 0"> No hay tareas guardadas </p>
        <v-list v-else :bg-color="tareas.length > 5 ? 'red-lighten-4' : 'blue-lighten-4'">
            <v-list-subheader > Mis tareas</v-list-subheader>
            <v-list-item v-for="task in tareas" :key="task" :title="task"> </v-list-item>
        </v-list>
    </v-container>
</template>

<style lang="css" scoped>
.v-card {
    width: 30.4%;
    height: 100px;
}
</style>