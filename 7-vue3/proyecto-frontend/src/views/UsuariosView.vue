<script setup>
import { ref, computed } from 'vue'
import UsuarioCard from '@/components/UsuarioCard.vue';

const usuarios = ref([])
const sueldoMinimo = ref(0)
function eliminar(id) {
    usuarios.value = usuarios.value.filter(user => user.id !== id)
}
const usuariosFiltrados = computed(() =>
    usuarios.value.filter(u => u.sueldo >= sueldoMinimo.value)
)
async function cargarUsuariosDB() {
    const response = await fetch("http://127.0.0.1:8000/usuarios")
    usuarios.value = await response.json()
}
cargarUsuariosDB()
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
                    @eliminar="eliminar" />
            </v-col>
        </v-row>
        <p v-else> No hay usuarios con ese sueldo</p>
    </v-container>
</template>