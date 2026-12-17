<script setup>
const credenciales = ref({
    username: '',
    password: ''
})
</script>

<template>
<v-container>
    <v-row justify="center">
        <v-col cols="4">
            <v-card title="Iniciar sesión">
                <v-card-text>
                    <v-text-field label="Usuario" variant="outlined" v-model="credenciales.username"> </v-text-field>
                    <v-text-field label="Contraseña" variant="outlined" v-model="credenciales.password"> </v-text-field>
                </v-card-text> 
                <v-card-actions>
                    <v-spacer/>
                    <v-btn color="teal" @click="login" variant="outlined"> Iniciar sesión</v-btn>
                </v-card-actions>   
            </v-card>
        </v-col>
    </v-row>
</v-container>

</template>