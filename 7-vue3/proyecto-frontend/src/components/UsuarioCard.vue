<script setup>
import { ref } from 'vue'
defineProps({
    id:{ type: Number, required: true },
    username: { type: String, required: true },
    email: { type: String, required: true },
    sueldo: { type: Number, default: 300000 },
    activo: { type: Boolean, default: false },
})

const emit = defineEmits(['eliminar'])
</script>
<template>
    <v-card>
        <v-card-title> {{ username }}
            <v-chip :color="activo ? 'success' : 'error'" class="float-right">
                {{ activo ? 'Activo' : 'Inactivo' }}
            </v-chip>
        </v-card-title>
        <v-card-subtitle> {{email}} </v-card-subtitle>
        <v-card-text>
            <p class="mt-2">Sueldo: ${{ sueldo }}</p>
        </v-card-text>
        <v-card-actions>
            <v-spacer/>
            <v-btn color="error" variant="text" @click="emit('eliminar',id)"> Eliminar</v-btn>
        </v-card-actions>
    </v-card>
</template>