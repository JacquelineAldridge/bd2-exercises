<script setup>
import {ref} from 'vue'
import UsuarioCard from '@/components/UsuarioCard.vue';
const usuarios = ref([
    {id:1, username:'Ana', email: 'ana@gmail.com', activo: true , sueldo: 500000},
    {id:2, username:'Luis', email: 'luis@umag.cl', activo: true , sueldo: 900000},
    {id:3, username:'María', email: 'maria@hotmail.com', activo: false , sueldo: 1200000},
    {id:4, username:'Pedro', email: 'pedro@gmail.com', activo: true , sueldo: 1000000}
])

function eliminar(id){
    usuarios.value = usuarios.value.filter(user => user.id !== id)
}
</script>
<template>
<v-container>
    <h2 class="text-indigo-darken-2"> Usuarios </h2>
    <v-row>
        <v-col v-for="user in usuarios" 
        :key="user.id" cols="4">
        <UsuarioCard 
           :id="user.id"
           :username="user.username"
           :email="user.email"
           :sueldo="user.sueldo"
           :activo="user.activo"
           @eliminar="eliminar"
        />
        </v-col>
    </v-row>
</v-container>
</template>