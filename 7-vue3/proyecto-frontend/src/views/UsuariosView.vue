<script setup>
import { ref, computed, onMounted } from 'vue'
import UsuarioCard from '@/components/UsuarioCard.vue';

const nuevoUsuario = ref({ username: '', fullname: '', email: '', password: '' })
const usuarios = ref([])
const sueldoMinimo = ref(0)
const error = ref(null)

async function eliminar(id) {
    // usuarios.value = usuarios.value.filter(user => user.id !== id)
    console.log(id)
    if (!confirm('Seguro que quiere eliminar este usuario?'))
        return
    const response = await fetch(`http://127.0.0.1:8000/usuarios/${id}`,
        {
            method: 'DELETE'
        }
    )
    if (!response.ok) {
        error.value = `No se pudo eliminar el usuario (${response.status})`
        return
    }
    await cargarUsuariosDB()
}
const usuariosFiltrados = computed(() =>
    usuarios.value.filter(u => u.sueldo >= sueldoMinimo.value)
)
async function cargarUsuariosDB() {
    const response = await fetch("http://127.0.0.1:8000/usuarios")
    usuarios.value = await response.json()
}

async function crearUsuario() {
    error.value = null
    console.log(nuevoUsuario.value, JSON.stringify(nuevoUsuario.value))
    const response = await fetch("http://127.0.0.1:8000/usuarios/", {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(nuevoUsuario.value)
    }
    )
    if (!response.ok) {
        error.value = `No se puede crear el usuario (${response.status})`
        return
    }
    nuevoUsuario.value = { username: '', email: '', password: '', fullname: '' }
    await cargarUsuariosDB()
}
onMounted(() =>
    cargarUsuariosDB()
)
</script>
<template>
    <v-container>
        <h2 class="text-indigo-darken-2"> Usuarios </h2>
        <v-text-field v-model.number="sueldoMinimo" label="Sueldo mínimo" type="number" variant="outlined" class="w-25">
        </v-text-field>
        <v-row v-if="usuarios.length > 0">
            <v-col v-for="user in usuarios" :key="user.id" cols="4">
                <UsuarioCard :id="user.id" :username="user.username" :email="user.email" :activo="user.is_active"
                    @eliminar="eliminar(user.id)" />
            </v-col>
        </v-row>
        <p v-else> No hay usuarios con ese sueldo</p>
    </v-container>
    <v-container>
        <v-card title="Nuevo usuario">
            <v-card-text>
                <v-row>
                    <v-col cols="4">
                        <v-text-field label="Nombre de usuario" variant="outlined" v-model="nuevoUsuario.username">
                        </v-text-field>
                    </v-col>
                    <v-col cols="4">
                        <v-text-field label="Nombre completo" variant="outlined" v-model="nuevoUsuario.fullname">
                        </v-text-field>
                    </v-col>
                    <v-col cols="4">
                        <v-text-field label="Email" variant="outlined" v-model="nuevoUsuario.email"> </v-text-field>
                    </v-col>
                    <v-col cols="4">
                        <v-text-field label="Contraseña" variant="outlined" type="password"
                            v-model="nuevoUsuario.password"> </v-text-field>
                    </v-col>
                </v-row>
                <v-alert v-if="error" type="error" variant="tonal" class="mb-4"> {{ error }} </v-alert>
                <v-btn color="primary" @click="crearUsuario"> Guardar </v-btn>
            </v-card-text>
        </v-card>
    </v-container>
</template>